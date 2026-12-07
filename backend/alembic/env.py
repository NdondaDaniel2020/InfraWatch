import asyncio
import sys
from logging.config import fileConfig
from pathlib import Path

import sqlalchemy as sa
from alembic.ddl.impl import DefaultImpl
from sqlalchemy import Column, MetaData, PrimaryKeyConstraint, String, Table, pool
from sqlalchemy.engine import Connection
from sqlalchemy.ext.asyncio import create_async_engine

from alembic import context


# Customizar a tabela de versão do Alembic para suportar revision IDs > 32 caracteres
def _custom_version_table_impl(
    self,
    *,
    version_table: str,
    version_table_schema: str | None,
    version_table_pk: bool,
    **kw,
) -> Table:
    vt = Table(
        version_table,
        MetaData(),
        Column("version_num", String(128), nullable=False),
        schema=version_table_schema,
    )
    if version_table_pk:
        vt.append_constraint(PrimaryKeyConstraint("version_num", name=f"{version_table}_pkc"))
    return vt


DefaultImpl.version_table_impl = _custom_version_table_impl

# Garantir que a raiz de backend esteja no sys.path para resolução de src.*
BASE_DIR = Path(__file__).resolve().parents[1]
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

import src.contexts.iam.database.models
import src.contexts.inventory.database.models
import src.core.database.models  # noqa: F401
from src.core.config import get_settings
from src.core.database.base_model import Base
from src.core.database.session import build_async_database_url

# this is the Alembic Config object, which provides
# access to the values within the .ini file in use.
config = context.config

# Interpret the config file for Python logging.
if config.config_file_name is not None:
    fileConfig(config.config_file_name, disable_existing_loggers=False)

target_metadata = Base.metadata


def get_url() -> str:
    """Obtém a URL do banco de dados garantindo conexão DDL direta ao PostgreSQL.

    Prioridade:
    1. sqlalchemy.url do alembic.ini (configurado via testes)
    2. ALEMBIC_DATABASE_URL (conexão direta na porta 5432, ignorando PgBouncer)
    3. DATABASE_URL das settings (normalizando pgbouncer:6432 -> postgres:5432 se necessário)
    """
    import os

    # Permite sobrescrever via alembic config (útil para testes com SQLite)
    alembic_url = config.get_main_option("sqlalchemy.url")
    if alembic_url and alembic_url != "driver://user:pass@localhost/dbname":
        return alembic_url

    direct_url = os.environ.get("ALEMBIC_DATABASE_URL")
    if direct_url:
        return build_async_database_url(direct_url)

    settings = get_settings()
    url = build_async_database_url(settings.DATABASE_URL)
    return url.replace("@pgbouncer:6432/", "@postgres:5432/")


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode."""
    url = get_url()
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
        version_table_column_type=sa.String(128),
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
        version_table_column_type=sa.String(128),
    )

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    """Run migrations in 'online' mode with AsyncEngine."""
    url = get_url()
    async_engine = create_async_engine(url, poolclass=pool.NullPool)

    async with async_engine.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await async_engine.dispose()


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
