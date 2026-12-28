# Recipfy R03 — local MCP protocol spike
**Not for deployment.** Real MCP SDK and HTTP transport on loopback, synthetic food data, temporary SQLite, test bearer tokens generated at runtime. No real OAuth authorization server, Instagram access, Muse account, external adapter, or production code. Do not expose this process through a public tunnel. The fake issuer intentionally cannot issue tokens.

## Reproduce
Python 3.12 recommended, isolated virtual environment.
```bash
cd poc/r03_mcp
python -m venv .venv
# activate .venv for your OS
python -m pip install -r requirements.txt
python -m py_compile server.py test_protocol.py
python test_protocol.py
```
Test starts server on 127.0.0.1 and chooses a free port, generates three random ephemeral tokens, runs real SDK clients, seeds the local grant and single-use approval as a trusted test fixture, then terminates server and removes temp DB. Do not reuse real credentials. No login required. Network to package registry is needed only when installing dependencies. Versions are top-level pins for reproduction, not a production dependency lock.

## What is actually exercised
Seven tools listed by an independently running client: search_foods, calculate_nutrition, import_recipe, get_recipe, save_recipe, send_to_myfitpenpal, get_sync_status. Structured results include ok/error, status, and provenance. Import accepts structured data supplied by the caller (a synthetic Reel URL is just provenance; no extraction or fetch). It creates a private draft and uses idempotency; incomplete recipe cannot finalize. Client subject and scopes come from test bearer authenticator, not user input. An explicitly seeded local integration grant and single-use approval allow only a simulated delivery; results explicitly state external_write=false and consumption_logged=false.

## Known limitations
- OAuth issuance, refresh, token expiry/revocation, HTTPS, actual Satortenet/Meta integration, authorization consent UX, rate limiting, security scanning, real food tables, fuzzy ingredient matching, revision/edit route, user-facing review/publishing UI, async delivery/outbox retry, remote API delivery and load tests are NOT implemented. Do not claim full security, production readiness or compliance.
- SDK 1.29.0 negotiates MCP 2025-11-25 in this test. Current published 2026-07-28 specification differs; check negotiated client support, newer SDK and OAuth discovery before remote deployment. Requirements are tested direct dependencies (review transitives and advisories).
- No real nutritional values; fixtures are synthetic by design. No real food or user information may be stored here.
- Local single-process test; not a framework recommendation for production. Satortenet Worker/TypeScript integration remains a candidate.
See TEST_RESULTS.txt for captured actual test output.
