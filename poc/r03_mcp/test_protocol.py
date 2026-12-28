"""Real loopback HTTP+MCP integration tests; no external systems or secrets."""
from __future__ import annotations
import asyncio, os, secrets, socket, sqlite3, subprocess, sys, tempfile, time
from pathlib import Path
import httpx
from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

HERE=Path(__file__).resolve().parent
async def test():
    with tempfile.TemporaryDirectory() as tmp:
        with socket.socket() as sock:
            sock.bind(("127.0.0.1",0))
            port=sock.getsockname()[1]
        path=str(Path(tmp)/"test.sqlite")
        keys={name:secrets.token_urlsafe(36) for name in ("A","B","READ")}
        env={**os.environ,"RECIPFY_POC_LOCAL_ONLY":"1","RECIPFY_POC_DB":path,"RECIPFY_POC_PORT":str(port),
             **{f"RECIPFY_POC_TOKEN_{k}":v for k,v in keys.items()}}
        url=f"http://127.0.0.1:{port}/mcp"
        log=Path(tmp)/"server.log"
        with log.open("w") as output:
            process=subprocess.Popen([sys.executable,str(HERE/"server.py")],env=env,stdout=output,stderr=output)
            count=0
            def check(notice,assertion):
                nonlocal count
                assert assertion,notice
                count+=1
                print(f"PASS {count:02d} {notice}",flush=True)
            try:
                async with httpx.AsyncClient(trust_env=False) as client:
                    for _ in range(100):
                        try:
                            response=await client.get(url)
                            break
                        except httpx.ConnectError:
                            if process.poll() is not None: raise RuntimeError("server exited")
                            await asyncio.sleep(.1)
                    else: raise RuntimeError("server unavailable")
                    check("HTTP unauthenticated request denied",response.status_code==401)
                    check("invalid bearer denied",(await client.get(url,headers={"Authorization":"Bearer invalid"})).status_code==401)
                from contextlib import AsyncExitStack
                async with AsyncExitStack() as stack:
                    sessions={}
                    for name,token in keys.items():
                        http=await stack.enter_async_context(httpx.AsyncClient(headers={"Authorization":f"Bearer {token}"},trust_env=False,timeout=10))
                        streams=await stack.enter_async_context(streamable_http_client(url,http_client=http,terminate_on_close=False))
                        s=await stack.enter_async_context(ClientSession(streams[0],streams[1]))
                        init=await s.initialize()
                        sessions[name]=s
                    check(f"SDK initialize 3 clients (protocol {init.protocolVersion})",bool(init.protocolVersion))
                    tools=await sessions["A"].list_tools()
                    check("7 MCP tools and annotations",len(tools.tools)==7 and all(t.annotations for t in tools.tools))
                    async def call(client_name,tool,**args):
                        result=await sessions[client_name].call_tool(tool,args)
                        if result.isError: return {"tool_error":True}
                        return result.structuredContent
                    foods=await call("READ","search_foods",query="arroz")
                    check("read-only catalog fixture found",foods["items"][0]["food_id"]=="fixture-arroz")
                    full=[{"name":"Arroz","food_id":"fixture-arroz","grams":"150"},
                          {"name":"Feijão","food_id":"fixture-feijao","grams":"50"}]
                    n=await call("READ","calculate_nutrition",ingredients=full,portions=2)
                    check("macro arithmetic deterministic, 190 kcal / 2",n["complete"] and n["total"]=={"energy_kcal":"190.000","carbohydrate_g":"36.000","protein_g":"7.000","fat_g":"2.000"} and n["per_portion"]["energy_kcal"]=="95.000")
                    partial=[*full,{"name":"Ingrediente sem quantidade"}]
                    p=await call("READ","calculate_nutrition",ingredients=partial,portions=2)
                    check("unknown ingredient marked incomplete",not p["complete"] and len(p["missing"])==1)
                    check("negative quantity rejected",(await call("READ","calculate_nutrition",ingredients=[{"name":"x","grams":"-1"}])).get("tool_error"))
                    args={"name":"Receita de teste","source_url":"https://www.instagram.com/reel/fixture-only/","ingredients":full,"portions":2,"method":"Misturar ingredientes (fixture).","request_key":"req-1"}
                    check("read-only token cannot import",(await call("READ","import_recipe",**args)).get("tool_error"))
                    check("untrusted URL rejected",(await call("A","import_recipe",**{**args,"source_url":"http://127.0.0.1/x"}))["error"]=="INVALID_SOURCE")
                    recipe=await call("A","import_recipe",**args)
                    rid=recipe["id"]
                    check("import creates private draft",recipe["status"]=="draft")
                    check("idempotent import",(await call("A","import_recipe",**args))["id"]==rid)
                    check("same key changed payload conflict",(await call("A","import_recipe",**{**args,"name":"Alterado"}))["error"]=="IDEMPOTENCY_CONFLICT")
                    check("account B cannot read",(await call("B","get_recipe",recipe_id=rid))["error"]=="NOT_FOUND")
                    check("account B cannot save",(await call("B","save_recipe",recipe_id=rid))["error"]=="NOT_FOUND")
                    draft=await call("A","import_recipe",**{**args,"ingredients":partial,"request_key":"req-2"})
                    check("incomplete recipe cannot be saved",(await call("A","save_recipe",recipe_id=draft["id"]))["error"]=="REVIEW_REQUIRED")
                    check("complete recipe saved",(await call("A","save_recipe",recipe_id=rid))["status"]=="saved")
                    check("without grant cannot deliver",(await call("A","send_to_myfitpenpal",recipe_id=rid,request_key="sync-1",approval_id="no"))["error"]=="GRANT_REQUIRED")
                    with sqlite3.connect(path) as c:
                        c.execute("INSERT INTO grants VALUES (?,?)",("test-a",1))
                    check("without trusted approval cannot deliver",(await call("A","send_to_myfitpenpal",recipe_id=rid,request_key="sync-1",approval_id="no"))["error"]=="APPROVAL_REQUIRED")
                    approve=secrets.token_urlsafe(24)
                    with sqlite3.connect(path) as c:
                        c.execute("INSERT INTO approvals VALUES (?,?,?,?,0)",(approve,"test-a",rid,int(time.time())+60))
                    check("account B cannot transfer A recipe",(await call("B","send_to_myfitpenpal",recipe_id=rid,request_key="sync-1",approval_id=approve))["error"]=="NOT_FOUND")
                    delivery=await call("A","send_to_myfitpenpal",recipe_id=rid,request_key="sync-1",approval_id=approve)
                    check("local simulation explicit; no external write or consumption",delivery["status"]=="simulated_delivery" and not delivery["external_write"] and not delivery["consumption_logged"])
                    check("same transfer replay same ID",(await call("A","send_to_myfitpenpal",recipe_id=rid,request_key="sync-1",approval_id=approve))["delivery_id"]==delivery["delivery_id"])
                    check("one-time approval cannot start new transfer",(await call("A","send_to_myfitpenpal",recipe_id=rid,request_key="sync-2",approval_id=approve))["error"]=="APPROVAL_REQUIRED")
                    check("account B cannot read delivery",(await call("B","get_sync_status",delivery_id=delivery["delivery_id"]))["error"]=="NOT_FOUND")
                    check("owner reads delivery status",(await call("A","get_sync_status",delivery_id=delivery["delivery_id"]))["status"]=="simulated_delivery")
                    with sqlite3.connect(path) as c:
                        c.execute("UPDATE grants SET allowed=0 WHERE owner='test-a'")
                        saved=c.execute("SELECT count(*) FROM recipes").fetchone()[0]
                        deliveries=c.execute("SELECT count(*) FROM deliveries").fetchone()[0]
                    check("revoked grant stops replay",(await call("A","send_to_myfitpenpal",recipe_id=rid,request_key="sync-1",approval_id=approve))["error"]=="GRANT_REQUIRED")
                    check("SQLite persisted two recipes and one simulated delivery",saved==2 and deliveries==1)
                print(f"RESULT: {count} checks passed; no external systems accessed")
            except Exception:
                # Logs in a temporary directory are not uploaded. No test tokens logged.
                print(log.read_text()[-3500:],file=sys.stderr)
                raise
            finally:
                process.terminate()
                try: process.wait(timeout=5)
                except subprocess.TimeoutExpired:
                    process.kill(); process.wait()
if __name__=="__main__":
    asyncio.run(test())
