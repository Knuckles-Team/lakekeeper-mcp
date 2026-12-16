# CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT — Implementation tasks

Governing spec: [spec.md](spec.md). Design: [plan.md](plan.md). Rows: [requirements.md](requirements.md).

Each task line reads `- [ ] T001 [P] [US1] <ID>-R012.4 description`. Order is producer first.

- [x] T001 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001 Default content.
- [x] T002 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R002 The pack extends only the core ontology.
- [x] T003 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R003 Serve the scion-sdk 0.16 line: move the pin, relock, and bind the test.
- [ ] T004 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1 Add the runtime coverage verification: `tests/test_runtime_coverage.py` loads the pinned Lakekeeper Iceberg REST catalog universe fixture and the served tool registry and asserts that every universe operation maps to exactly one served tool; bound test `tests/test_runtime_coverage.py::test_lakekeeper_universe_is_covered` (planned).
- [ ] T005 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R005 Serve the surface through the package aggregator: keep the declaration module as the re-export, keep the served surface byte-identical and bind the differential test.
- [ ] T006 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006 Commit the narration source (docs/video/script.json + scene.json) and the scene content digest record.
- [ ] T007 [US1] CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R007 Bind the contract test, embed the video by release asset URL in README.md and keep the digest record in step with the sources.
