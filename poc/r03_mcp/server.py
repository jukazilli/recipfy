"""Local-only R03 protocol spike. No production credentials, no OAuth issuer or external writes."""
from __future__ import annotations
import hashlib, hmac, json, os, sqlite3, time, uuid
from contextlib import contextmanager
from decimal import Decimal, ROUND_HALF_UP
from typing import Annotated, Any
from urllib.parse import urlsplit
from mcp.server.fastmcp import FastMCP
from mcp.server.auth.provider import AccessToken
from mcp.server.auth.settings import AuthSettings
from mcp.server.auth.middleware.auth_context import get_access_token
from mcp.types import ToolAnnotations
from pydantic import BaseModel, ConfigDict, Field, StringConstraints

# Synthetic fixtures deliberately not described as TACO or nutrient recommendations.
FOODS = {
    "fixture-arroz": ("Arroz cozido (fixture)", "100", "20", "3", "1"),
    "fixture-feijao": ("Feijão cozido (fixture)", "80", "12", "5", "1"),
    "fixture-frango": ("Frango grelhado (fixture)", "160", "0", "30", "4"),
}
Text = Annotated[str, StringConstraints(strip_whitespace=True, min_length=1, max_length=160)]
Grams = Annotated[Decimal, Field(gt=0, le=100000, max_digits=9, decimal_places=3)]
Count = Annotated[int, Field(strict=True, ge=1, le=1000)]
class Ingredient(BaseModel):
    model_config = ConfigDict(extra="forbid")
    name: Text
    food_id: Text | None = None
    grams: Grams | None = None

def db_path():
    return os.environ["RECIPFY_POC_DB"]

@contextmanager
def db():
    con = sqlite3.connect(db_path(), timeout=5)
    con.row_factory = sqlite3.Row
    try:
        with con:
            yield con
    finally:
        con.close()

def initialize_db():
    with db() as c:
        c.executescript("""
        CREATE TABLE IF NOT EXISTS recipes (
            id TEXT PRIMARY KEY, owner TEXT NOT NULL, request_key TEXT NOT NULL,
            payload_hash TEXT NOT NULL, data TEXT NOT NULL, status TEXT NOT NULL CHECK(status IN ('draft','saved')),
            UNIQUE(owner,request_key)
        );
        CREATE TABLE IF NOT EXISTS grants (
            owner TEXT PRIMARY KEY, allowed INTEGER NOT NULL CHECK(allowed IN (0,1))
        );
        CREATE TABLE IF NOT EXISTS approvals (
            id TEXT PRIMARY KEY, owner TEXT NOT NULL, recipe_id TEXT NOT NULL,
            expires INTEGER NOT NULL, used INTEGER NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS deliveries (
            id TEXT PRIMARY KEY, owner TEXT NOT NULL, recipe_id TEXT NOT NULL,
            request_key TEXT NOT NULL, status TEXT NOT NULL,
            UNIQUE(owner,request_key), UNIQUE(owner,recipe_id)
        );
        """)

def fail(code, **extra):
    return {"ok":False, "error":code, **extra}

def principal(scope):
    token = get_access_token()
    if token is None or not token.subject or scope not in token.scopes:
        # Controlled MCP tool error; no owner accepted from input.
        raise PermissionError("INSUFFICIENT_SCOPE")
    return token.subject

def numeric(items: list[Ingredient], portions: int | None = None):
    totals = [Decimal(0)] * 4
    missing = []
    for i, item in enumerate(items):
        if item.food_id not in FOODS or item.grams is None:
            missing.append({"index":i, "name":item.name,
                            "reason":"unknown_food_or_quantity"})
            continue
        for j, value in enumerate(FOODS[item.food_id][1:]):
            totals[j] += Decimal(value) * item.grams / 100
    def rounded(n):
        return str(n.quantize(Decimal("0.001"), rounding=ROUND_HALF_UP))
    fields = ("energy_kcal","carbohydrate_g","protein_g","fat_g")
    total = dict(zip(fields, map(rounded, totals)))
    return {"complete":not missing, "missing":missing, "basis":"synthetic_fixture_only",
            "total":total,
            "per_portion":dict(zip(fields, (rounded(x/portions) for x in totals))) if portions else None}

def source_allowed(source_url: str):
    try:
        u = urlsplit(source_url)
        return (u.scheme == "https" and u.hostname in {
            "instagram.com","www.instagram.com","example.test"
        } and not u.username and not u.password and u.port in (None,443)
                and not u.query and not u.fragment and bool(u.path.strip("/"))
                and not any(ch.isspace() or ord(ch)<32 for ch in source_url))
    except ValueError:
        return False

SCOPES = ["foods:read","recipes:read","recipes:write","integrations:write"]
class LocalVerifier:
    """Test-only bearer token mapping; no real OAuth authorization server."""
    def __init__(self, port):
        self.resource = f"http://127.0.0.1:{port}/mcp"
        self.tokens = [(os.environ[key], sub, scopes) for key, sub, scopes in (
            ("RECIPFY_POC_TOKEN_A","test-a",SCOPES),
            ("RECIPFY_POC_TOKEN_B","test-b",SCOPES),
            ("RECIPFY_POC_TOKEN_READ","test-read",["foods:read","recipes:read"]),
        )]
        if any(len(t)<32 for t,_,_ in self.tokens) or len({t for t,_,_ in self.tokens}) != 3:
            raise ValueError("Use distinct random test tokens >=32 characters")
    async def verify_token(self, token):
        for expected, sub, scopes in self.tokens:
            if hmac.compare_digest(token,expected):
                return AccessToken(token=token,client_id="local-poc",subject=sub,
                                   scopes=scopes,resource=self.resource)
        return None

def build_server(port: int):
    initialize_db()
    mcp = FastMCP("Recipfy R03 local test", host="127.0.0.1", port=port,
                  stateless_http=True,json_response=True,max_request_body_size=65536,
                  token_verifier=LocalVerifier(port),
                  auth=AuthSettings(issuer_url="https://not-a-real-issuer.example.test",
                                    resource_server_url=f"http://127.0.0.1:{port}/mcp",
                                    required_scopes=[]))
    read = ToolAnnotations(readOnlyHint=True,openWorldHint=False)
    write = ToolAnnotations(readOnlyHint=False,destructiveHint=False,idempotentHint=True,openWorldHint=False)

    @mcp.tool(annotations=read,structured_output=True)
    def search_foods(query: Text) -> dict[str, Any]:
        """Search synthetic food records by name or identifier."""
        principal("foods:read")
        q = query.casefold()
        return {"ok":True,"source":"synthetic_fixture_only",
                "items":[{"food_id":k,"name":v[0]} for k,v in FOODS.items() if q in (k+" "+v[0]).casefold()]}

    @mcp.tool(annotations=read,structured_output=True)
    def calculate_nutrition(ingredients: Annotated[list[Ingredient],Field(min_length=1,max_length=50)],
                            portions: Count | None = None) -> dict[str, Any]:
        """Calculate fixture nutrients; incomplete items are not guessed."""
        principal("foods:read")
        return {"ok":True,**numeric(ingredients,portions)}

    @mcp.tool(annotations=write,structured_output=True)
    def import_recipe(name: Text, source_url: Annotated[str,Field(max_length=500)],
                      ingredients: Annotated[list[Ingredient],Field(min_length=1,max_length=50)],
                      portions: Count | None, request_key: Text,
                      method: Annotated[str,Field(max_length=4000)] = "") -> dict[str, Any]:
        """Create a PRIVATE draft from structured data; does not fetch the source, publish, or deliver."""
        owner = principal("recipes:write")
        if not source_allowed(source_url):
            return fail("INVALID_SOURCE")
        data = {"name":name,"source_url":source_url,"ingredients":[i.model_dump(mode="json") for i in ingredients],
                "portions":portions,"method":method}
        payload = json.dumps(data,ensure_ascii=False,sort_keys=True)
        digest = hashlib.sha256(payload.encode()).hexdigest()
        with db() as c:
            c.execute("BEGIN IMMEDIATE")
            old = c.execute("SELECT id,payload_hash,status FROM recipes WHERE owner=? AND request_key=?",
                            (owner,request_key)).fetchone()
            if old:
                if old["payload_hash"] != digest:
                    return fail("IDEMPOTENCY_CONFLICT")
                return {"ok":True,"id":old["id"],"status":old["status"],"replayed":True}
            rid = str(uuid.uuid4())
            c.execute("INSERT INTO recipes VALUES (?,?,?,?,?,?)",(rid,owner,request_key,digest,payload,"draft"))
        return {"ok":True,"id":rid,"status":"draft","replayed":False,"nutrition":numeric(ingredients,portions)}

    @mcp.tool(annotations=read,structured_output=True)
    def get_recipe(recipe_id: Text) -> dict[str, Any]:
        """Read only the caller's private recipe."""
        owner=principal("recipes:read")
        with db() as c:
            row=c.execute("SELECT data,status FROM recipes WHERE id=? AND owner=?",(recipe_id,owner)).fetchone()
        if not row:
            return fail("NOT_FOUND")
        data=json.loads(row["data"])
        return {"ok":True,"id":recipe_id,"status":row["status"],"recipe":data,
                "nutrition":numeric([Ingredient.model_validate(i) for i in data["ingredients"]],data["portions"])}

    @mcp.tool(annotations=write,structured_output=True)
    def save_recipe(recipe_id: Text) -> dict[str, Any]:
        """Mark a complete private draft as saved. Never publish."""
        owner=principal("recipes:write")
        with db() as c:
            c.execute("BEGIN IMMEDIATE")
            row=c.execute("SELECT data,status FROM recipes WHERE id=? AND owner=?",(recipe_id,owner)).fetchone()
            if not row: return fail("NOT_FOUND")
            data=json.loads(row["data"])
            n=numeric([Ingredient.model_validate(i) for i in data["ingredients"]],data["portions"])
            if not n["complete"] or data["portions"] is None or not data["method"].strip():
                return fail("REVIEW_REQUIRED",missing=n["missing"],
                            missing_portions=data["portions"] is None,missing_method=not data["method"].strip())
            c.execute("UPDATE recipes SET status='saved' WHERE id=? AND owner=?",(recipe_id,owner))
        return {"ok":True,"id":recipe_id,"status":"saved"}

    @mcp.tool(annotations=write,structured_output=True)
    def send_to_myfitpenpal(recipe_id: Text, request_key: Text, approval_id: Text) -> dict[str, Any]:
        """LOCAL SIMULATION ONLY. Require active grant and one-time approval from trusted test fixture; no network delivery or meal logging."""
        owner=principal("integrations:write")
        with db() as c:
            c.execute("BEGIN IMMEDIATE")
            row=c.execute("SELECT status FROM recipes WHERE id=? AND owner=?",(recipe_id,owner)).fetchone()
            if not row: return fail("NOT_FOUND")
            grant=c.execute("SELECT allowed FROM grants WHERE owner=?",(owner,)).fetchone()
            if not grant or not grant["allowed"]: return fail("GRANT_REQUIRED")
            if row["status"]!="saved": return fail("REVIEW_REQUIRED")
            old=c.execute("SELECT id,recipe_id,status FROM deliveries WHERE owner=? AND request_key=?",
                          (owner,request_key)).fetchone()
            if old:
                if old["recipe_id"] != recipe_id: return fail("IDEMPOTENCY_CONFLICT")
                return {"ok":True,"delivery_id":old["id"],"status":old["status"],"replayed":True}
            approval=c.execute("SELECT id FROM approvals WHERE id=? AND owner=? AND recipe_id=? AND used=0 AND expires>?",
                               (approval_id,owner,recipe_id,int(time.time()))).fetchone()
            if not approval: return fail("APPROVAL_REQUIRED")
            prior=c.execute("SELECT id FROM deliveries WHERE owner=? AND recipe_id=?",(owner,recipe_id)).fetchone()
            if prior: return fail("ALREADY_SIMULATED")
            did=str(uuid.uuid4())
            c.execute("UPDATE approvals SET used=1 WHERE id=?",(approval_id,))
            c.execute("INSERT INTO deliveries VALUES (?,?,?,?,?)",(did,owner,recipe_id,request_key,"simulated_delivery"))
        return {"ok":True,"delivery_id":did,"status":"simulated_delivery","replayed":False,
                "external_write":False,"consumption_logged":False}

    @mcp.tool(annotations=read,structured_output=True)
    def get_sync_status(delivery_id: Text) -> dict[str, Any]:
        """Read local simulation status, never claim a real destination received anything."""
        owner=principal("recipes:read")
        with db() as c:
            row=c.execute("SELECT status,recipe_id FROM deliveries WHERE id=? AND owner=?",(delivery_id,owner)).fetchone()
        return {"ok":True,"status":row["status"],"recipe_id":row["recipe_id"],"external_write":False} if row else fail("NOT_FOUND")
    return mcp

if __name__ == "__main__":
    if os.environ.get("RECIPFY_POC_LOCAL_ONLY") != "1":
        raise SystemExit("Local demonstration only; set RECIPFY_POC_LOCAL_ONLY=1")
    build_server(int(os.environ.get("RECIPFY_POC_PORT","8765"))).run(transport="streamable-http")
