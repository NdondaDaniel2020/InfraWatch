"""Testes unitários para compatibilidade do AsyncEngine com PgBouncer (Issue #232)."""

from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import patch

from src.core.database.session import build_async_database_url, get_engine


def test_build_async_database_url_converts_postgres_and_sqlite() -> None:
    assert build_async_database_url("postgresql://u:p@pgbouncer:6432/db") == (
        "postgresql+asyncpg://u:p@pgbouncer:6432/db"
    )
    assert build_async_database_url("sqlite:///./test.db") == "sqlite+aiosqlite:///./test.db"


def test_get_engine_disables_statement_cache_for_pgbouncer() -> None:
    """Garante que statement_cache_size e prepared_statement_cache_size sejam 0 no asyncpg."""
    get_engine.cache_clear()
    fake_settings = SimpleNamespace(
        DATABASE_URL="postgresql://infrawatch_user:secret@pgbouncer:6432/infrawatch_db",
        DB_STATEMENT_TIMEOUT_MS=5000,
        DB_LOCK_TIMEOUT_MS=3000,
        DB_POOL_SIZE=20,
        DB_MAX_OVERFLOW=10,
        DB_POOL_TIMEOUT=30,
        DB_POOL_PRE_PING=True,
    )

    with (
        patch("src.core.database.session.get_settings", return_value=fake_settings),
        patch("src.core.database.session.create_async_engine") as mock_create_engine,
    ):
        get_engine()
        mock_create_engine.assert_called_once()
        _, kwargs = mock_create_engine.call_args
        connect_args = kwargs["connect_args"]
        assert connect_args["statement_cache_size"] == 0
        assert connect_args["prepared_statement_cache_size"] == 0
        assert connect_args["server_settings"]["statement_timeout"] == "5000"
        assert connect_args["server_settings"]["lock_timeout"] == "3000"

    get_engine.cache_clear()
