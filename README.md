# Lakekeeper

[Pages](https://knuckles-team.github.io/lakekeeper-mcp/) | [Canopy](https://knuckles-team.github.io/architecture/#repo=lakekeeper-mcp) | [Organization](https://knuckles-team.github.io/)

[![PyPI](https://img.shields.io/pypi/v/lakekeeper-mcp)](https://pypi.org/project/lakekeeper-mcp/) [![License](https://img.shields.io/pypi/l/lakekeeper-mcp)](LICENSE) [![CI](https://github.com/Knuckles-Team/lakekeeper-mcp/actions/workflows/connector.yml/badge.svg)](https://github.com/Knuckles-Team/lakekeeper-mcp/actions/workflows/connector.yml)

Browse the warehouses, namespaces, tables and snapshots of a Lakekeeper Iceberg catalog and load its layout into the knowledge graph.

## What you can ask

- Which namespaces and tables are in my analytics warehouse?
- How many snapshots does the sales.orders table have, and when was the last one committed?
- Show how the schema of sales.orders changed over time.

## Use it through Arbora

```bash
arbora plugin install --harness <harness>
```

`<harness>` is one of `claude-code`, `opencode`, `codex`, `grok`. Then ask your harness to find the tools: `find(intent="Lakekeeper tools")`. Arbora serves this connector as the fleet server `lakekeeper-mcp`.

If `find` does not list the tools, the connector is not enabled in your Arbora yet. Ask the operator of your Arbora to enable `lakekeeper-mcp`, or start it yourself as below.

Without Arbora, install the package and start the server yourself:

```bash
pip install lakekeeper-mcp
LAKEKEEPER_URL=https://lakekeeper.example.com lakekeeper-mcp --transport stdio
```

## Example

Lists the warehouses the catalog knows; nothing is changed.

```python
act(
    op="fleet.call",
    params={
        "server": "lakekeeper-mcp",
        "tool": "lakekeeper_list_warehouses",
        "arguments": {},
    },
)
```

## Tools by purpose

18 tools; 16 only read and change nothing. The last column names every tool that changes or removes data.

| Purpose | What you can do | Tools that change or remove data |
|---|---|---|
| Warehouses and server | List warehouses, read one warehouse and its storage profile, and read server information. | none |
| Namespaces and tables | List namespaces and tables and read a namespace or a full table definition. | none |
| History | List a table's committed snapshots and its schema versions. | none |
| Ownership | Read which system owns writes to a table and record that a table is engine-owned. | `lakekeeper_set_engine_owned` |
| Maintenance | Report snapshot count and age for a table and get the instructions for expiring snapshots or compacting; nothing is run. | none |
| Knowledge graph | Walk one warehouse's catalog and load it into the knowledge graph as typed nodes. | `lakekeeper_ingest_catalog` |

## Settings

| Setting | Required | What it does |
|---|---|---|
| `LAKEKEEPER_URL` | yes | The address of your Lakekeeper server. |
| `LAKEKEEPER_WAREHOUSE` | no | The warehouse the catalog tools work on by default. |
| `LAKEKEEPER_SERVICE_CLIENT_ID` | no | OAuth client id for a server that requires sign-in. |
| `LAKEKEEPER_SERVICE_CLIENT_SECRET` | no | OAuth client secret that goes with the client id. |
| `LAKEKEEPER_OAUTH_TOKEN_URL` | no | Token endpoint used to sign in. |

Transport, port, TLS profile and telemetry settings that every connector shares come from the SDK (`SCION_*` and `MCP_*`; see the scion-sdk documentation). Secrets are never written to logs.

## Development

```bash
scripts/bootstrap.sh
uv run pytest
```

Architecture and the full environment-variable reference are in [`docs/`](docs/).

## License

MIT. See [LICENSE](LICENSE).
