# Lakekeeper

Connects to a Lakekeeper Iceberg catalog so you can list warehouses and tables, read snapshots, and request compaction or snapshot expiry.

**Ask your agent**

- Which warehouses and tables are in the catalog?
- When was the last snapshot taken for this table?
- Who owns this namespace and which engines can write to it?

**Use it through Arbora.** Connect your assistant once with `arbora plugin install --harness <your harness>`,
then ask in plain words, or look for its tools with `find(intent="Lakekeeper tools")`. [How to use Arbora](/use/).

**Install it on its own**

```
pip install lakekeeper-mcp
```

**What needs your approval.** Anything that changes data asks first, for example `lakekeeper_request_compaction`, `lakekeeper_request_expire_snapshots`, `lakekeeper_set_engine_owned`.
