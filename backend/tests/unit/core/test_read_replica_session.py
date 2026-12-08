"""Testes unitários para separação leitura/escrita (Read Replicas) na camada de sessão."""

from __future__ import annotations

from collections.abc import Iterator
from typing import get_args, get_type_hints

import pytest

from src.contexts.inventory.api.dependencies.services import DeviceQueryServiceDep
from src.contexts.telemetry.api.dependencies.services import TelemetryQueryServiceDep
from src.core.config import get_settings
from src.core.database.session import (
    get_engine,
    get_read_db_session,
    get_read_engine,
    get_read_session_factory,
    get_session_factory,
)
from src.core.web.dependencies.database import ReadDbSessionDep


def _clear_db_caches() -> None:
    get_read_session_factory.cache_clear()
    get_session_factory.cache_clear()
    get_read_engine.cache_clear()
    get_engine.cache_clear()
    get_settings.cache_clear()


@pytest.fixture
def isolated_db_settings(monkeypatch: pytest.MonkeyPatch) -> Iterator[pytest.MonkeyPatch]:
    """Isola caches de configuração e engines durante os testes de réplica."""
    _clear_db_caches()
    try:
        yield monkeypatch
    finally:
        _clear_db_caches()


def test_read_engine_falls_back_to_primary_when_replica_not_configured(
    isolated_db_settings: pytest.MonkeyPatch,
) -> None:
    """Sem READ_REPLICA_DATABASE_URL, get_read_engine deve reutilizar get_engine."""
    isolated_db_settings.setenv("DATABASE_URL", "sqlite+aiosqlite:///:memory:")
    isolated_db_settings.delenv("READ_REPLICA_DATABASE_URL", raising=False)

    primary = get_engine()
    read = get_read_engine()
    assert read is primary


@pytest.mark.asyncio
async def test_read_engine_uses_dedicated_replica_when_configured(
    isolated_db_settings: pytest.MonkeyPatch,
    tmp_path,
) -> None:
    """Com READ_REPLICA_DATABASE_URL, get_read_engine cria engine dedicada."""
    primary_db = tmp_path / "primary.db"
    replica_db = tmp_path / "replica.db"
    isolated_db_settings.setenv("DATABASE_URL", f"sqlite+aiosqlite:///{primary_db}")
    isolated_db_settings.setenv("READ_REPLICA_DATABASE_URL", f"sqlite+aiosqlite:///{replica_db}")

    primary = get_engine()
    read = get_read_engine()
    assert read is not primary
    assert str(replica_db) in str(read.url)

    async for session in get_read_db_session():
        assert session.bind is read
        break

    await read.dispose()
    await primary.dispose()


def test_query_service_dependencies_use_read_session_dep() -> None:
    """Garante que ReadDbSessionDep e os serviços CQRS de leitura estão conectados."""
    read_dep_meta = get_args(ReadDbSessionDep)[1]
    assert read_dep_meta.dependency is get_read_db_session

    telemetry_dep_meta = get_args(TelemetryQueryServiceDep)[1]
    assert (
        get_type_hints(telemetry_dep_meta.dependency, include_extras=True)["session"]
        is ReadDbSessionDep
    )

    inventory_dep_meta = get_args(DeviceQueryServiceDep)[1]
    assert (
        get_type_hints(inventory_dep_meta.dependency, include_extras=True)["session"]
        is ReadDbSessionDep
    )
