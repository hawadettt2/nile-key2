from datetime import timedelta
from unittest.mock import MagicMock, patch

import pytest
from apscheduler.triggers.interval import IntervalTrigger

import app.core.eta_scheduler as eta
from app.core.eta_scheduler import (
    _batch_submit_job,
    _poll_eta_statuses_job,
    get_scheduler,
    init_scheduler,
    shutdown_scheduler,
    start_scheduler,
)


@pytest.fixture(autouse=True)
def _reset_scheduler():
    eta._scheduler = None
    yield
    eta._scheduler = None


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


# 1) init: job registration
def test_init_registers_two_jobs():
    s = init_scheduler()
    assert get_scheduler() is s
    ids = {j.id for j in s.get_jobs()}
    assert ids == {"eta_status_polling", "eta_batch_submit"}


def test_eta_status_polling_trigger_is_interval_1h():
    init_scheduler()
    s = get_scheduler()
    job = next(j for j in s.get_jobs() if j.id == "eta_status_polling")
    assert isinstance(job.trigger, IntervalTrigger)
    assert job.trigger.interval == timedelta(hours=1)


def test_eta_batch_submit_trigger_is_interval_1h_without_minute_offset():
    init_scheduler()
    s = get_scheduler()
    job = next(j for j in s.get_jobs() if j.id == "eta_batch_submit")
    assert isinstance(job.trigger, IntervalTrigger)
    # Documented comment says "at minute 5"; code has no minute offset.
    assert job.trigger.interval == timedelta(hours=1)
    assert job.trigger.interval.seconds == 3600


def test_job_defaults_and_misfire_grace_times():
    init_scheduler()
    s = get_scheduler()
    defaults = getattr(s, "_job_defaults", {})
    assert defaults.get("coalesce") is True
    assert defaults.get("max_instances") == 1
    assert defaults.get("misfire_grace_time") == 300
    batch = next(j for j in s.get_jobs() if j.id == "eta_batch_submit")
    assert batch.misfire_grace_time == 600


# 2) start/stop
def test_start_scheduler_runs_once_only():
    fake = _FakeScheduler()
    eta._scheduler = fake
    start_scheduler()
    start_scheduler()
    assert fake.starts == 1
    assert fake.running is True


def test_shutdown_scheduler_stops_and_clears():
    fake = _FakeScheduler()
    fake.running = True
    eta._scheduler = fake
    shutdown_scheduler()
    assert fake.shutdowns == 1
    assert eta._scheduler is None


# 3) polling job
def test_poll_job_calls_service_with_limit_100():
    with patch("app.services.eta.poll_pending_invoice_statuses") as poll:
        poll.return_value = {"message": "ok"}
        _poll_eta_statuses_job()
    poll.assert_called_once_with(limit=100)


def test_poll_job_swallows_exception():
    with patch("app.services.eta.poll_pending_invoice_statuses", side_effect=Exception("boom")):
        _poll_eta_statuses_job()  # must not raise


# 4) batch submit job
def test_batch_submit_prefers_default_connector():
    connectors = [{"id": 1, "is_default": True}, {"id": 2, "is_default": False}]
    with patch("app.services.eta.list_connectors", return_value=connectors):
        with patch("app.services.eta.submit_pending_batch") as submit:
            submit.return_value = {"message": "ok"}
            _batch_submit_job()
    submit.assert_called_once_with(connector_id=1)


def test_batch_submit_first_active_when_no_default():
    connectors = [{"id": 2, "is_default": False}, {"id": 3, "is_default": False}]
    with patch("app.services.eta.list_connectors", return_value=connectors):
        with patch("app.services.eta.submit_pending_batch") as submit:
            submit.return_value = {"message": "ok"}
            _batch_submit_job()
    submit.assert_called_once_with(connector_id=2)


def test_batch_submit_no_connectors_does_nothing():
    with patch("app.services.eta.list_connectors", return_value=[]):
        with patch("app.services.eta.submit_pending_batch") as submit:
            _batch_submit_job()
    submit.assert_not_called()


def test_batch_submit_swallows_exception():
    with patch("app.services.eta.list_connectors", side_effect=Exception("db down")):
        _batch_submit_job()  # must not raise


# 5) no overlap within one scheduler instance
def test_max_instances_is_one():
    init_scheduler()
    s = get_scheduler()
    assert getattr(s, "_job_defaults", {}).get("max_instances") == 1
