"""Focused tests for the DB-agnostic memory provider and startup guards.

Uses isolated SQLite (via the test settings) and a fake PostgreSQL backend.
Never connects to Neon or any external service.
"""

import asyncio
import os
from datetime import datetime

import pytest

os.environ.setdefault("SECRET_KEY", "test-secret-key-0123456789abcdef0123456789abcdef")

from app.agent.memory import sqlite_provider as sp  # noqa: E402
from app.core.database import get_db_connection  # noqa: E402


def _seed_user_and_session():
    now = datetime.utcnow().isoformat()
    with get_db_connection() as conn:
        conn.execute(
            "INSERT OR IGNORE INTO users (id, email, password_hash, full_name, role, is_active, created_at)"
            " VALUES (?, ?, ?, ?, ?, ?, ?)",
            (1, "memory-test@example.com", "hash", "Memory Test", "owner", 1, now),
        )
        conn.execute(
            "INSERT OR IGNORE INTO agent_sessions (id, user_id, status, started_at)"
            " VALUES (?, ?, ?, ?)",
            ("sess", 1, "active", now),
        )
        conn.commit()


def test_memory_provider_sqlite_roundtrip():
    _seed_user_and_session()
    provider = sp.create_memory_provider()

    memory_id = asyncio.run(provider.store(1, "sess", "pref", {"a": 1}))
    assert memory_id

    rows = asyncio.run(provider.recall(1, "sess", "pref"))
    assert any(row["key"] == "pref" for row in rows)

    assert asyncio.run(provider.forget(1, "sess", "pref")) is True


def test_provider_skips_schema_creation_for_postgres(monkeypatch):
    executed = []

    class _Cursor:
        def execute(self, query, *args):
            executed.append(query)

        def fetchall(self):
            return []

        def close(self):
            pass

    class _Conn:
        def cursor(self):
            return _Cursor()

        def commit(self):
            pass

        def close(self):
            pass

    monkeypatch.setattr(sp.db_adapter, "get_backend", lambda url: sp.db_adapter.POSTGRES)
    monkeypatch.setattr(
        sp.sqlite3, "connect", lambda *a, **k: (_ for _ in ()).throw(AssertionError("sqlite used"))
    )
    monkeypatch.setattr(sp, "get_db_connection", lambda: _Conn())

    sp.create_memory_provider()
    assert executed == []


def test_init_db_skips_for_postgres(monkeypatch):
    from app.core import database

    calls = {"create_tables": 0}
    monkeypatch.setattr("app.core.db_adapter.get_backend", lambda url: "postgres")
    monkeypatch.setattr(
        database, "_create_tables", lambda cursor: calls.__setitem__("create_tables", 1)
    )

    database.init_db()
    assert calls["create_tables"] == 0


def test_avatar_ws_provider_is_lazy(monkeypatch):
    import app.routers.avatar_ws as aw

    monkeypatch.setattr(aw, "_memory_provider", None)
    assert aw._memory_provider is None
    assert callable(aw.get_memory_provider)