# CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R002 The pack extends only the core ontology.
- [x] T003 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R003 Run on the scion-sdk the connector declares: bind the installed-version test.
- [ ] T004 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1 Add the runtime coverage verification: `tests/test_runtime_coverage.py` loads the pinned Lakekeeper Iceberg REST catalog universe fixture and the served tool registry and asserts that every universe operation maps to exactly one served tool; bound test `tests/test_runtime_coverage.py::test_lakekeeper_universe_is_covered` (planned).
- [ ] T005 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R005 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006 Data platform engineer agent.
- [ ] T007 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R007 Data steward agent.
- [ ] T008 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R008 Lakekeeper operator agent: inspect and govern the Iceberg catalog served by Lakekeeper.
- [ ] T009 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R009 The connector declares what it provides to the core.
- [ ] T010 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R011 Every prompt states what it changes and waits for approval on each destructive tool it names.
- [ ] T011 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R012 Every hand-written tool states its effect: read, write or destructive.
