"""Gerenciamento de conexões assíncronas do SQLAlchemy 2.0 para o InfraWatch.

Configura o AsyncEngine com pool de conexões dimensionado para alta concorrência
e sessionmaker assíncrono com expire_on_commit=False.
"""

from collections.abc import AsyncGenerator
from functools import lru_cache
from typing import Any

from sqlalchemy import pool
from sqlalchemy.ext.asyncio import (
    AsyncEngine,
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)

from src.core.config import get_settings


def build_async_database_url(url: str) -> str:
    """Garante que a URL do banco utilize os drivers assíncronos (asyncpg ou aiosqlite)."""
    if url.startswith("postgresql://"):
        return url.replace("postgresql://", "postgresql+asyncpg://", 1)
    if url.startswith("sqlite:///"):
        return url.replace("sqlite:///", "sqlite+aiosqlite:///", 1)
    return url


def _build_engine(raw_url: str) -> AsyncEngine:
    """Constrói um AsyncEngine com configurações de pool e compatibilidade PgBouncer."""
    settings = get_settings()
    db_url = build_async_database_url(raw_url)

    engine_kwargs: dict[str, Any] = {
        "echo": False,
    }

    # SQLite (usado em testes in-memory) requer StaticPool ou NullPool e não suporta pool_size
    if "sqlite" in db_url:
        engine_kwargs["connect_args"] = {"check_same_thread": False}
        if ":memory:" in db_url:
            engine_kwargs["poolclass"] = pool.StaticPool
    else:
        # Configurações de Pool para PostgreSQL em alta concorrência,
        # compatibilidade com PgBouncer (pool_mode=transaction) e proteção
        # contra queries e locks lentos (Checklist Hardening Ponto 2 / Issue #232)
        connect_args: dict[str, Any] = {
            "statement_cache_size": 0,
            "prepared_statement_cache_size": 0,
            "server_settings": {
                "statement_timeout": str(settings.DB_STATEMENT_TIMEOUT_MS),
                "lock_timeout": str(settings.DB_LOCK_TIMEOUT_MS),
            },
        }
        engine_kwargs.update(
            {
                "pool_size": settings.DB_POOL_SIZE,
                "max_overflow": settings.DB_MAX_OVERFLOW,
                "pool_timeout": settings.DB_POOL_TIMEOUT,
                "pool_pre_ping": settings.DB_POOL_PRE_PING,
                "connect_args": connect_args,
            }
        )

    return create_async_engine(db_url, **engine_kwargs)


@lru_cache(maxsize=1)
def get_engine() -> AsyncEngine:
    """Cria e retorna uma instância singleton do AsyncEngine primário (leitura/escrita)."""
    settings = get_settings()
    if not settings.DATABASE_URL:
        raise RuntimeError("DATABASE_URL não configurado")
    return _build_engine(settings.DATABASE_URL)


@lru_cache(maxsize=1)
def get_read_engine() -> AsyncEngine:
    """Retorna o AsyncEngine da réplica de leitura ou faz fallback para o primário."""
    settings = get_settings()
    if settings.READ_REPLICA_DATABASE_URL:
        return _build_engine(settings.READ_REPLICA_DATABASE_URL)
    return get_engine()


@lru_cache(maxsize=1)
def get_session_factory() -> async_sessionmaker[AsyncSession]:
    """Cria e retorna o sessionmaker configurado para sessões assíncronas."""
    engine = get_engine()
    return async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )


@lru_cache(maxsize=1)
def get_read_session_factory() -> async_sessionmaker[AsyncSession]:
    """Cria e retorna o sessionmaker configurado para consultas na réplica de leitura."""
    engine = get_read_engine()
    return async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
        autoflush=False,
    )


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Gerador assíncrono para obtenção e encerramento de sessão."""
    session_factory = get_session_factory()
    async with session_factory() as session:
        try:
            yield session
        finally:
            await session.close()


async def get_read_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Gerador assíncrono para obtenção e encerramento de sessão de leitura."""
    session_factory = get_read_session_factory()
    async with session_factory() as session:
        try:
            yield session
        finally:
            await session.close()


__all__ = [
    "build_async_database_url",
    "get_db_session",
    "get_engine",
    "get_read_db_session",
    "get_read_engine",
    "get_read_session_factory",
    "get_session_factory",
]
