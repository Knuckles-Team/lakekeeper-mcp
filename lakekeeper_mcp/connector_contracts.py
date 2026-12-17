"""Surface contracts: tool use, links, data locations and business roles."""

from scion_sdk.surface_contracts import (
    BusinessRole,
    DataLocation,
    Refusal,
    SurfaceLink,
    ToolStep,
    ToolUseContract,
)

CONTRACTS = (
    ToolUseContract(
        task="discover-catalog",
        description="Check the server and read the catalog config of a warehouse.",
        steps=(
            ToolStep(
                tool="lakekeeper_get_server_info",
                params=(),
                result=(
                    "lakekeeper-version",
                    "authz-backend",
                ),
            ),
            ToolStep(
                tool="lakekeeper_config",
                params=("warehouse",),
                result=(
                    "defaults",
                    "overrides",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="inspect-warehouses",
        description="List warehouses and read one with its storage profile.",
        steps=(
            ToolStep(
                tool="lakekeeper_list_warehouses",
                params=("project_id",),
                result=(
                    "warehouses",
                    "count",
                ),
            ),
            ToolStep(
                tool="lakekeeper_get_warehouse",
                params=("warehouse_id",),
                result=(
                    "id",
                    "name",
                    "storage-profile",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
            ToolStep(
                tool="lakekeeper_get_warehouse_storage_profile",
                params=("warehouse_id",),
                result=(
                    "bucket",
                    "region",
                ),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="browse-namespaces-and-tables",
        description="Walk namespaces down to a table.",
        steps=(
            ToolStep(
                tool="lakekeeper_list_namespaces",
                params=(
                    "warehouse",
                    "parent",
                ),
                result=(
                    "namespaces",
                    "count",
                ),
            ),
            ToolStep(
                tool="lakekeeper_get_namespace",
                params=(
                    "namespace",
                    "warehouse",
                ),
                result=(
                    "namespace",
                    "properties",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
            ToolStep(
                tool="lakekeeper_list_tables",
                params=(
                    "namespace",
                    "warehouse",
                ),
                result=(
                    "tables",
                    "count",
                ),
            ),
            ToolStep(
                tool="lakekeeper_get_table",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "metadata",
                    "schema",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="trace-table-history",
        description="Resolve a table's snapshots and schema evolution.",
        steps=(
            ToolStep(
                tool="lakekeeper_list_snapshots",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "snapshots",
                    "count",
                    "current_snapshot_id",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
            ToolStep(
                tool="lakekeeper_list_schema_versions",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "schemas",
                    "count",
                ),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="classify-table-ownership",
        description="Read and set a table's write-authority classification.",
        steps=(
            ToolStep(
                tool="lakekeeper_get_ownership",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "namespace",
                    "table",
                    "owner",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
            ToolStep(
                tool="lakekeeper_set_engine_owned",
                params=(
                    "namespace",
                    "table",
                    "owner",
                    "warehouse",
                ),
                result=(
                    "namespace",
                    "table",
                    "owner",
                ),
                refusals=(
                    Refusal(
                        code="CONFLICT",
                        when="the table is already classified lakekeeper-native",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="request-maintenance",
        description="Name a maintenance delegation target without executing it.",
        steps=(
            ToolStep(
                tool="lakekeeper_maintenance_status",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "snapshot_count",
                    "oldest_snapshot_age",
                ),
            ),
            ToolStep(
                tool="lakekeeper_request_expire_snapshots",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "delegate",
                    "executed_here",
                ),
                refusals=(
                    Refusal(
                        code="NOT_FOUND",
                        when="the warehouse, namespace or table does not exist",
                    ),
                ),
            ),
            ToolStep(
                tool="lakekeeper_request_compaction",
                params=(
                    "namespace",
                    "table",
                    "warehouse",
                ),
                result=(
                    "delegate",
                    "executed_here",
                ),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="check-change-events",
        description="Report whether a CloudEvents sink is configured.",
        steps=(
            ToolStep(
                tool="lakekeeper_cloudevents_status",
                params=(),
                result=(
                    "lakekeeper_version",
                    "queues",
                    "authz_backend",
                ),
                refusals=(
                    Refusal(
                        code="ACCESS_DENIED",
                        when="the credential lacks access to the operation",
                    ),
                    Refusal(
                        code="INVALID_ARGUMENT",
                        when="the upstream system rejects the input",
                    ),
                ),
            ),
        ),
    ),
    ToolUseContract(
        task="ingest-catalog",
        description="Mirror warehouses, namespaces, tables and snapshots into the knowledge graph.",
        steps=(
            ToolStep(
                tool="lakekeeper_list_warehouses",
                params=("project_id",),
                result=("warehouses",),
            ),
            ToolStep(
                tool="lakekeeper_ingest_catalog",
                params=(
                    "warehouse",
                    "include_schemas",
                ),
                result=("ingested",),
                refusals=(
                    Refusal(
                        code="UNAVAILABLE", when="the knowledge graph rejects the write"
                    ),
                ),
            ),
        ),
    ),
)

LINKS = (
    SurfaceLink(
        task="discover-catalog",
        tools=(
            "lakekeeper_get_server_info",
            "lakekeeper_config",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-platform-engineer",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="inspect-warehouses",
        tools=(
            "lakekeeper_list_warehouses",
            "lakekeeper_get_warehouse",
            "lakekeeper_get_warehouse_storage_profile",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-platform-engineer",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="browse-namespaces-and-tables",
        tools=(
            "lakekeeper_list_namespaces",
            "lakekeeper_get_namespace",
            "lakekeeper_list_tables",
            "lakekeeper_get_table",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-platform-engineer",
            "lakekeeper-mcp-data-steward",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="trace-table-history",
        tools=(
            "lakekeeper_list_snapshots",
            "lakekeeper_list_schema_versions",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-platform-engineer",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="classify-table-ownership",
        tools=(
            "lakekeeper_get_ownership",
            "lakekeeper_set_engine_owned",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-steward",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="request-maintenance",
        tools=(
            "lakekeeper_maintenance_status",
            "lakekeeper_request_expire_snapshots",
            "lakekeeper_request_compaction",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-platform-engineer",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="check-change-events",
        tools=("lakekeeper_cloudevents_status",),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-platform-engineer",
        ),
        skills=("lakekeeper-catalog-operations",),
    ),
    SurfaceLink(
        task="ingest-catalog",
        tools=(
            "lakekeeper_list_warehouses",
            "lakekeeper_ingest_catalog",
        ),
        prompts=(
            "lakekeeper-mcp-operator",
            "lakekeeper-mcp-data-steward",
        ),
        skills=("lakekeeper-kg-ingestion",),
    ),
)

LOCATIONS = (
    DataLocation(
        "iceberg-catalog",
        (
            "IcebergCatalog",
            "IcebergNamespace",
            "IcebergTable",
            "IcebergSnapshot",
            "IcebergSchemaVersion",
        ),
        "LAKEKEEPER_URL",
        "lakekeeper_list_tables",
        federation_key="table",
        route_param="warehouse",
    ),
    DataLocation(
        "lake-warehouses",
        ("LakeWarehouse",),
        "LAKEKEEPER_URL",
        "lakekeeper_list_warehouses",
        federation_key="id",
    ),
)

ROLES = (
    BusinessRole(
        "data platform engineer",
        tasks=(
            "discover-catalog",
            "inspect-warehouses",
            "browse-namespaces-and-tables",
            "trace-table-history",
            "request-maintenance",
            "check-change-events",
        ),
    ),
    BusinessRole(
        "data steward",
        tasks=(
            "browse-namespaces-and-tables",
            "classify-table-ownership",
            "ingest-catalog",
        ),
    ),
)

#: What each hand-written tool does: read, write (adds or edits, recoverable) or destructive
#: (overwrites, deletes, sends, runs code or changes access); served as the tool's annotations.
EFFECTS = {
    "lakekeeper_cloudevents_status": "read",
    "lakekeeper_config": "read",
    "lakekeeper_get_namespace": "read",
    "lakekeeper_get_ownership": "read",
    "lakekeeper_get_table": "read",
    "lakekeeper_get_warehouse": "read",
    "lakekeeper_ingest_catalog": "write",
    "lakekeeper_list_namespaces": "read",
    "lakekeeper_list_schema_versions": "read",
    "lakekeeper_list_snapshots": "read",
    "lakekeeper_list_tables": "read",
    "lakekeeper_list_warehouses": "read",
    "lakekeeper_maintenance_status": "read",
    "lakekeeper_request_compaction": "read",
    "lakekeeper_request_expire_snapshots": "read",
}
