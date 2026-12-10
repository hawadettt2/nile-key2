from contextlib import contextmanager
from datetime import timedelta
from unittest.mock import MagicMock, patch

import pytest
from apscheduler.triggers.interval import IntervalTrigger

import app.core.shipping_scheduler as sh
from app.core.shipping_scheduler import (
    _poll_tracking_job,
    get_scheduler,
    init_scheduler,
    shutdown_scheduler,
    start_scheduler,
)


@pytest.fixture(autouse=True)
def _reset_scheduler():
    sh._scheduler = None
    yield
    sh._scheduler = None


class _FakeScheduler:
    def __init__(self):
        self.running = False
        self.starts = 0
        self.shutdowns = 0

    def start(self):
        self.starts += 1
        self.running = True

    def shutdown(self, wait=False):
        self.shutdowns += 1
        self.running = False


class _Cursor:
    def __init__(self, rows, exec_exc):
        self._rows = rows
        self._exec_exc = exec_exc
        self.executed = None

    def execute(self, q, p=None):
        self.executed = (q, p)
        if self._exec_exc is not None:
            raise self._exec_exc

    def fetchall(self):
        return self._rows


class _Conn:
    def __init__(self, rows, exec_exc):
        self._rows = rows
        self._exec_exc = exec_exc
        self.closed = False
        self._cursor = None

    def cursor(self):
        self._cursor = _Cursor(self._rows, self._exec_exc)
        return self._cursor

    def close(self):
        self.closed = True


@contextmanager
def _ctx(conn):
    try:
        yield conn
    finally:
        conn.close()


def _patch_db(rows, exec_exc=None):
    conn = _Conn(rows, exec_exc)
    return conn, patch("app.core.database.get_db_connection", lambda: _ctx(conn))


# 1) init
def test_init_registers_single_job():
    s = init_scheduler()
    assert get_scheduler() is s
    jobs = s.get_jobs()
    assert len(jobs) == 1
    assert jobs[0].id == "shipping_tracking_poll"


def test_trigger_interval_24h():
    init_scheduler()
    job = get_scheduler().get_jobs()[0]
    assert isinstance(job.trigger, IntervalTrigger)
    assert job.trigger.interval == timedelta(hours=24)


def test_job_defaults():
    init_scheduler()
    defaults = getattr(get_scheduler(), "_job_defaults", {})
    assert defaults.get("coalesce") is True
    assert defaults.get("max_instances") == 1
    assert defaults.get("misfire_grace_time") == 300


# 2) start/stop
def test_start_scheduler_runs_once_only():
    fake = _FakeScheduler()
    sh._scheduler = fake
    start_scheduler()
    start_scheduler()
    assert fake.starts == 1
    assert fake.running is True


def test_shutdown_scheduler_stops_and_clears():
    fake = _FakeScheduler()
    fake.running = True
    sh._scheduler = fake
    shutdown_scheduler()
    assert fake.shutdowns == 1
    assert sh._scheduler is None


# 3) tracking query
def test_poll_queries_booked_with_limit_100():
    conn, patcher = _patch_db(rows=[])
    with patcher:
        with patch("app.services.shipping.track_shipment") as track:
            _poll_tracking_job()
    q = conn._cursor.executed[0]
    assert "status = 'booked'" in q
    assert "provider_shipment_id IS NOT NULL" in q
    assert "LIMIT 100" in q
    track.assert_not_called()


def test_poll_calls_track_per_shipment():
    rows = [{"id": 1, "tracking_number": "T1"}, {"id": 2, "tracking_number": "T2"}]
    _, patcher = _patch_db(rows=rows)
    with patcher:
        with patch("app.services.shipping.track_shipment") as track:
            _poll_tracking_job()
    assert [c.args[0] for c in track.call_args_list] == ["T1", "T2"]


# 4) per-shipment isolation
def test_poll_isolates_per_shipment_failure():
    rows = [{"id": 1, "tracking_number": "T1"},
            {"id": 2, "tracking_number": "T2"},
            {"id": 3, "tracking_number": "T3"}]
    _, patcher = _patch_db(rows=rows)
    with patcher:
        with patch("app.services.shipping.track_shipment") as track:
            track.side_effect = [Exception("boom"), None]
            _poll_tracking_job()  # must not raise
    assert track.call_count == 3  # continued after first failure


# 5) general error handling + resource cleanup
def test_poll_handles_db_error_and_closes():
    conn, patcher = _patch_db(rows=[], exec_exc=Exception("db down"))
    with patcher:
        with patch("app.services.shipping.track_shipment") as track:
            _poll_tracking_job()  # must not raise
    assert conn.closed is True
    track.assert_not_called()
