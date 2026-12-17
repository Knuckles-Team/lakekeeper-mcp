# Configuration

The code (`auth.py`, `mcp/mcp_lakekeeper.py`, `kg_ingest.py`) is the source of
truth for every setting below. Transport, port, tool-mode and telemetry settings
shared by every connector come from the SDK.

| Setting | Default | Meaning |
|---|---|---|
| `LAKEKEEPER_URL` | `http://localhost:8181` | Bare Lakekeeper origin, never including `/catalog` (see below). |
| `LAKEKEEPER_WAREHOUSE` | empty | Default warehouse; every tool and the catalog ingest also accept an explicit `warehouse` argument. |
| `LAKEKEEPER_SERVICE_CLIENT_ID` | `lakekeeper-service` | Client-credentials client id. |
| `LAKEKEEPER_SERVICE_CLIENT_SECRET` | none | Client-credentials secret. Required: without it no token is minted and calls fail. |
| `LAKEKEEPER_OAUTH_SCOPE` | `lakekeeper` | Scope requested for the token. Never leave it at the shared-client default `catalog`. |
| `LAKEKEEPER_OAUTH_TOKEN_URL` | derived | Full token URL; takes precedence over the Keycloak derivation. |
| `LAKEKEEPER_KEYCLOAK_URL` | `http://localhost:8080` | Keycloak base URL used to derive the token URL. |
| `LAKEKEEPER_KEYCLOAK_REALM` | `homelab` | Realm used to derive the token URL: `<url>/realms/<realm>/protocol/openid-connect/token`. |
| `LAKEKEEPER_TLS_PROFILE` / `LAKEKEEPER_TLS_PROFILE_REF` | none | Named outbound TLS trust policy, applied to both the catalog client and the token request. |

Tokens are minted per process with the client-credentials grant, cached, and
refreshed shortly before they expire; there is no static token setting.

## The `scope=lakekeeper` landmine

Lakekeeper's Keycloak client (`lakekeeper-service`) is provisioned for
`scope=lakekeeper`. The shared Iceberg-REST/OAuth2 client convention multiple SDKs
default to is `scope=catalog` — a token minted with that default is silently
rejected. `auth.py` passes `scope=lakekeeper` explicitly on every token
request and also checks the **granted** scope includes it,
rejecting the token outright otherwise (fail closed, not a delayed 403 three
calls later).

## The `/catalog/v1` root

`LAKEKEEPER_URL` is the bare Lakekeeper origin (e.g. `http://localhost:8181`)
— **never** including `/catalog`. The client appends `/catalog/v1/...` (Iceberg
REST) and `/management/v1/...` (Lakekeeper's own Management API) itself.
Pointing this env var at `.../catalog` is the most common first-time
misconfiguration and presents as a confusing 404, not an auth error.

## TLS

`LAKEKEEPER_TLS_PROFILE` and `LAKEKEEPER_TLS_PROFILE_REF` select a named outbound
TLS trust policy (resolved through `scion_sdk.tls`). Use it when Lakekeeper or
Keycloak is served with a certificate from a private CA.
