"""refactor(database): remover chaves estrangeiras cruzadas entre bounded contexts

Revision ID: 021_drop_cross_context_foreign_keys
Revises: 020_create_sanitized_views_and_readonly_role
Create Date: 2026-12-08 08:12:00.000000

Remove as constraints de ForeignKey que cruzam fronteiras de Bounded Contexts
(alerting, network_topology, sla, system -> devices, organizations, users),
preservando colunas UUID e índices para desacoplamento físico de persistência.
"""

from __future__ import annotations

import sqlalchemy as sa

from alembic import op

# revision identifiers, used by Alembic.
revision = "021_drop_cross_context_foreign_keys"
down_revision = "020_create_sanitized_views_and_readonly_role"
branch_labels = None
depends_on = None

CROSS_CONTEXT_FKS: list[tuple[str, str, str, str, str | None]] = [
    ("incidents", "device_id", "devices", "id", "CASCADE"),
    ("incidents", "organization_id", "organizations", "id", "CASCADE"),
    ("incidents", "operator_id", "users", "id", "SET NULL"),
    ("topology_nodes", "device_id", "devices", "id", "SET NULL"),
    ("maintenance_windows", "device_id", "devices", "id", "CASCADE"),
    ("maintenance_windows", "organization_id", "organizations", "id", "CASCADE"),
    ("system_settings", "updated_by", "users", "id", "SET NULL"),
]


def _drop_fk_on_postgresql(
    bind: sa.Connection,
    table_name: str,
    column_name: str,
    referred_table: str,
) -> None:
    inspector = sa.inspect(bind)
    if not inspector.has_table(table_name):
        return
    for fk in inspector.get_foreign_keys(table_name):
        if (
            fk.get("referred_table") == referred_table
            and fk.get("constrained_columns") == [column_name]
            and fk.get("name")
        ):
            op.drop_constraint(fk["name"], table_name, type_="foreignkey")


def upgrade() -> None:
    """Remove chaves estrangeiras cruzadas entre Bounded Contexts."""
    bind = op.get_bind()
    if bind.dialect.name == "sqlite":
        # Em SQLite as FKs anônimas não possuem nome para drop_constraint;
        # a remoção no modelo ORM garante schema limpo em novos bancos.
        return

    for table_name, column_name, referred_table, _, _ in CROSS_CONTEXT_FKS:
        _drop_fk_on_postgresql(bind, table_name, column_name, referred_table)


def downgrade() -> None:
    """Restaura as chaves estrangeiras cruzadas caso seja necessário rollback."""
    bind = op.get_bind()
    if bind.dialect.name == "sqlite":
        return

    inspector = sa.inspect(bind)
    for table_name, column_name, referred_table, referred_col, ondelete in CROSS_CONTEXT_FKS:
        if not inspector.has_table(table_name):
            continue
        fk_name = f"fk_{table_name}_{column_name}_{referred_table}"
        op.create_foreign_key(
            fk_name,
            table_name,
            referred_table,
            [column_name],
            [referred_col],
            ondelete=ondelete,
        )
