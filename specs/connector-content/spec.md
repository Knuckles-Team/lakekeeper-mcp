# CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT — The connector serves its packaged content

Part: conn.data.lakekeeper-mcp — lakekeeper-mcp

Owner: lakekeeper-mcp. Cross-repo IDs: `SCION-CONNECTOR-CONTROL-R071`, `SCION-CONNECTOR-CONTROL-R073`.

## Purpose and user stories

The `lakekeeper-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

## Why a new spec

The specs of this repository were read; none owns this capability. This spec states it for this connector only.

## Scope and interfaces

In scope: the rows of [requirements.md](requirements.md). Out of scope: the SDK modules and the engine, which own the shared capabilities.

## User Scenarios & Testing

### User Story 1 - The connector serves its packaged content (Priority: P1)

The `lakekeeper-mcp` server serves its packaged skills, prompts and ontology to any client, with no wiring of its own.

**Acceptance Scenarios**:

1. **Given** the connector is configured, **When** the behaviour of row `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001` (default content) is exercised, **Then** `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt.

### Edge Cases

- If `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001` is not met, its proving test fails: default content.

## Requirements

- **FR-001**: Default content. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001`.
- **FR-002**: The packaged ontology extends only the core ontology and redeclares no core term (`CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R002`).
- **FR-003**: Data platform engineer agent. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006`.
- **FR-004**: Data steward agent. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R007`.
- **FR-005**: Lakekeeper operator agent: inspect and govern the Iceberg catalog served by Lakekeeper. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R008`.
- **FR-006**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R009`.

## Success Criteria

- **SC-001**: `resources/list` includes `skill://` and `ontology://`; `prompts/list` includes each packaged prompt. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001`.
- **SC-002**: The prompt `lakekeeper-mcp-data-platform-engineer` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006`.
- **SC-003**: The prompt `lakekeeper-mcp-data-steward` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R007`.
- **SC-004**: The prompt `lakekeeper-mcp-operator` is named by exactly one row that states its outcome, tools, changes, approvals and refusals. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R008`.
- **SC-005**: Every prompt states what it changes and waits for approval on each destructive tool it names. Rows: `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R009`.

## Assumptions

- The external system is reachable with operator-supplied credentials.
- The SDK and engine contracts the rows cite are at the floors declared in `pyproject.toml`.

## Traceability

| Label | Rows | Design section | Test ID | Evidence |
|---|---|---|---|---|
| FR-001 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R001` | [plan.md](plan.md) | T-001 | [test-spec.md](test-spec.md) |
| FR-002 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R002` | plan.md Production caller chain | T-002 | tests/test_ontology_extends_core.py::test_pack_declares_no_core_term |
| FR-003 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R006` | [plan.md](plan.md) | T-003 | [test-spec.md](test-spec.md) |
| FR-004 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R007` | [plan.md](plan.md) | T-004 | [test-spec.md](test-spec.md) |
| FR-005 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R008` | [plan.md](plan.md) | T-005 | [test-spec.md](test-spec.md) |
| FR-006 | `CONN-LAKEKEEPER-MCP-CONNECTOR-CONTENT-R009` | plan.md Production caller chain | T-006 | tests/test_prompt_approval.py::test_every_prompt_waits_for_approval_on_the_destructive_tools_it_names |

## Cross-connector use cases

The lakekeeper-mcp connector's served record classes join with the classes other fleet connectors serve through the identities below. Each competency question joins a class this connector serves with a declared core class the fleet's queries read.

### CQ-1 Which served lake warehouse records do the fleet's warehouse queries cover?

- Join keys: the served lake warehouse identity to the warehouse catalog it rolls up onto.
- OWL: :LakeWarehouse rdfs:subClassOf core:Warehouse.
- SHACL: every served lake warehouse resolves to its declared core:Warehouse parent.
- UQL: SELECT ?x WHERE { ?x a lakekeeper:LakeWarehouse }.

### CQ-2 Which served iceberg catalog records do the fleet's data catalog queries cover?

- Join keys: the served iceberg catalog identity to the data catalog catalog it rolls up onto.
- OWL: :IcebergCatalog rdfs:subClassOf core:DataCatalog.
- SHACL: every served iceberg catalog resolves to its declared core:DataCatalog parent.
- UQL: SELECT ?x WHERE { ?x a lakekeeper:IcebergCatalog }.

### CQ-3 Which served iceberg namespace records do the fleet's collection queries cover?

- Join keys: the served iceberg namespace identity to the collection catalog it rolls up onto.
- OWL: :IcebergNamespace rdfs:subClassOf core:Collection.
- SHACL: every served iceberg namespace resolves to its declared core:Collection parent.
- UQL: SELECT ?x WHERE { ?x a lakekeeper:IcebergNamespace }.
