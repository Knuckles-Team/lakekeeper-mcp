"""What Lakekeeper provides to the core (SCION-CONNECTOR-CONTROL-R075.9).

Declared in typed code; the served ``connector://resources`` is derived from it.
The ``PROFILE`` block is what the README and the connector page are rendered from.
"""

from __future__ import annotations

from scion_sdk.manifest.connector_declaration import (
    ConnectorDeclaration,
)
from scion_sdk.manifest.connector_profile import (
    ConnectorProfile,
    ProfileExample,
    ProfilePurpose,
    ProfileSetting,
)

PROFILE = ConnectorProfile(
    sentence=(
        "Browse the warehouses, namespaces, tables and snapshots of a Lakekeeper Iceberg catalog "
        "and load its layout into the knowledge graph."
    ),
    asks=(
        "Which namespaces and tables are in my analytics warehouse?",
        "How many snapshots does the sales.orders table have, and when was the last one committed?",
        "Show how the schema of sales.orders changed over time.",
    ),
    example=ProfileExample(
        tool="lakekeeper_list_warehouses",
        arguments={},
        text="Lists the warehouses the catalog knows; nothing is changed.",
    ),
    purposes=(
        ProfilePurpose(
            purpose="Warehouses and server",
            can_do="List warehouses, read one warehouse and its storage profile, and read server information.",
            tools=(
                "lakekeeper_list_warehouses",
                "lakekeeper_get_warehouse",
                "lakekeeper_get_warehouse_storage_profile",
                "lakekeeper_get_server_info",
                "lakekeeper_config",
                "lakekeeper_cloudevents_status",
            ),
        ),
        ProfilePurpose(
            purpose="Namespaces and tables",
            can_do="List namespaces and tables and read a namespace or a full table definition.",
            tools=(
                "lakekeeper_list_namespaces",
                "lakekeeper_get_namespace",
                "lakekeeper_list_tables",
                "lakekeeper_get_table",
            ),
        ),
        ProfilePurpose(
            purpose="History",
            can_do="List a table's committed snapshots and its schema versions.",
            tools=("lakekeeper_list_snapshots", "lakekeeper_list_schema_versions"),
        ),
        ProfilePurpose(
            purpose="Ownership",
            can_do="Read which system owns writes to a table and record that a table is engine-owned.",
            tools=("lakekeeper_get_ownership", "lakekeeper_set_engine_owned"),
        ),
        ProfilePurpose(
            purpose="Maintenance",
            can_do="Report snapshot count and age for a table and get the instructions for expiring snapshots or compacting; nothing is run.",
            tools=(
                "lakekeeper_maintenance_status",
                "lakekeeper_request_expire_snapshots",
                "lakekeeper_request_compaction",
            ),
        ),
        ProfilePurpose(
            purpose="Knowledge graph",
            can_do="Walk one warehouse's catalog and load it into the knowledge graph as typed nodes.",
            tools=("lakekeeper_ingest_catalog",),
        ),
    ),
    settings=(
        ProfileSetting(
            name="LAKEKEEPER_URL",
            required=True,
            meaning="The address of your Lakekeeper server.",
            example="https://lakekeeper.example.com",
        ),
        ProfileSetting(
            name="LAKEKEEPER_WAREHOUSE",
            required=False,
            meaning="The warehouse the catalog tools work on by default.",
        ),
        ProfileSetting(
            name="LAKEKEEPER_SERVICE_CLIENT_ID",
            required=False,
            meaning="OAuth client id for a server that requires sign-in.",
        ),
        ProfileSetting(
            name="LAKEKEEPER_SERVICE_CLIENT_SECRET",
            required=False,
            meaning="OAuth client secret that goes with the client id.",
        ),
        ProfileSetting(
            name="LAKEKEEPER_OAUTH_TOKEN_URL",
            required=False,
            meaning="Token endpoint used to sign in.",
        ),
    ),
)

DECLARATION = ConnectorDeclaration.provides_nothing(
    title="Lakekeeper",
    profile=PROFILE,
)
