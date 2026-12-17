# CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT — Test specification

Governing spec: [spec.md](spec.md).

| Test ID | Requirement | Proving test | Expected observation |
|---|---|---|---|
| T-001 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001` | `tests/test_default_content_surfaces.py` | The listings include the packaged skills, ontology and prompts. |
| T-002 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R002` | `tests/test_ontology_extends_core.py::test_pack_declares_no_core_term` | The packaged Turtle redeclares no core class or property. |
| T-003 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006` | `tests/test_agent_rows.py` | The prompt `lakekeeper-mcp-data-platform-engineer` has exactly one row and the row names only tools the prompt holds. |
| T-004 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R007` | `tests/test_agent_rows.py` | The prompt `lakekeeper-mcp-data-steward` has exactly one row and the row names only tools the prompt holds. |
| T-005 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R008` | `tests/test_agent_rows.py` | The prompt `lakekeeper-mcp-operator` has exactly one row and the row names only tools the prompt holds. |
| T-006 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R009` | `tests/test_connector_declaration.py::test_the_declaration_names_only_what_the_connector_serves` | Test: every named tool and parameter is served. |

## Row test entries

- `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R003`: `tests/test_scion_sdk_served.py::test_the_installed_scion_sdk_satisfies_every_declared_requirement` — reads every scion-sdk requirement from pyproject.toml, asserts the installed scion-sdk satisfies each, and drives the SDK RefusalError the served refusals ride on.
- `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1`: `tests/test_runtime_coverage.py::test_lakekeeper_universe_is_covered` (planned; the verification change adds the test): every operation of the pinned universe fixture maps to exactly one served tool, and the test fails while listing any uncovered operation.
- `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R005`: `tests/test_surface_aggregator.py::test_the_served_surface_is_byte_identical` (planned): the served surface reads byte-identical through the declaration module alone and through the aggregator's reachable modules.


## Failure modes

| Row | Invalid input | Missing dependency | Concurrency or race | Partial failure | Retry and idempotency | Timeout or limit | Authz boundary | Upgrade, migration, rollback |
|---|---|---|---|---|---|---|---|---|
| `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R003` | n/a: the row reads a manifest and the installed distribution, it takes no input | n/a: the dependency set is fixed by pyproject.toml | n/a: resolution is single-threaded at build time | n/a: an unsatisfied requirement fails the bound test whole | n/a: reading them is a pure read | n/a: no I/O beyond the local files | n/a: the row holds no credential | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R003` (the bound test fails when the installed scion-sdk leaves a declared range) |
| `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1` | n/a: the test validates the pinned universe fixture before it maps anything | n/a: the test input is the pinned universe fixture; a missing fixture refuses the verification before any claim is made | n/a: the verification is a single test pass over a static registry; no runtime state | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1` (a partially mapped surface fails the test; coverage is all-or-nothing) | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1` (the mapping is deterministic: same fixture and registry, same result) | n/a: no runtime limit; the fixture is bounded by the pinned universe | n/a: the tool surface is the boundary; the verification reads the registry, not the server | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R004.1` (a new upstream version re-extracts the fixture and re-proves the row) |
| `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R005` | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R005` (a malformed aggregator re-export refuses at the reader, naming the module and the line). | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R005` (the reader follows the aggregator's in-package imports; without the reachable modules it reads nothing rather than a partial surface). | n/a: the audit reads the package offline and holds no shared state. | n/a: the audit reads every reachable module in one run and reports all gaps at once. | n/a: the read is deterministic over the package content. | n/a: the read sets no limit and walks the package only. | n/a: the audit reads the package and holds no credentials. | n/a: the re-export is a module shape inside the package; a rollback restores the single-module declaration file. |
| `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006` | n/a: the declaration is authored code | n/a: it needs only the SDK | n/a: read once at start | n/a: built whole | n/a: deterministic | n/a: bounded | n/a: it gates certification only | n/a: older SDKs never import the module |
