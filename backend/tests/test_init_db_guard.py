"""Focused tests for T-002: init_db SQLite-only guard."""

import os
import sqlite3

import pytest

from app.core import database, db_adapter
from app.core.config import settings


def test_init_db_creates_sqlite_schema(tmp_path, monkeypatch):
    db = tmp_path / "t002.db"
    monkeypatch.setattr(settings, "DATABASE_URL", "sqlite:///%s" % db)
    database.init_db()
    con = sqlite3.connect(str(db))
    try:
        n = con.execute(
            "SELECT count(*) FROM sqlite_master "
            "WHERE type='table' AND name NOT LIKE 'sqlite_%'"
        ).fetchone()[0]
        assert n == 40
    finally:
        con.close()


def test_init_db_skips_ddl_for_postgres(monkeypatch):
    monkeypatch.setattr(db_adapter, "get_backend", lambda url: db_adapter.POSTGRES)
    calls = {"n": 0}

    def _boom():
        calls["n"] += 1
        raise AssertionError("get_db_connection must not be called for PostgreSQL")

    monkeypatch.setattr(database, "get_db_connection", _boom)
    database.init_db()
    assert calls["n"] == 0