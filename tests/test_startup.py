"""Import-time smoke test — every module in the package must import cleanly."""


def test_startup():
    import lakekeeper_mcp.api_client
    import lakekeeper_mcp.auth
    import lakekeeper_mcp.kg_ingest
    import lakekeeper_mcp.mcp.mcp_lakekeeper
    import lakekeeper_mcp.mcp_server
    import lakekeeper_mcp.models
