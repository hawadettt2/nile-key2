import types

import pytest

from app.agent.knowledge.faostat_provider import FaostatExternalSourceAdapter
from app.agent.knowledge.registry import KnowledgeProviderRegistry
from app.agent.knowledge.orchestrator import KnowledgeOrchestrator


def _entry(**over):
    base = {
        "Area Code": "100", "Item Code": "221", "Element Code": "5312",
        "Year": "2020", "Area": "India", "Item": "Almonds, in shell",
        "Element": "Area harvested", "Domain": "Crops and livestock products",
        "Domain Code": "QCL", "Unit": "tonnes",
    }
    base.update(over)
    return base


def _adapter(raw):
    adapter = FaostatExternalSourceAdapter(config={"base_url": "http://faostat.local", "source_id": "faostat"})

    async def fake_request(method, path, params=None):
        return raw

    adapter._client.request = fake_request
    return adapter


async def _query(adapter, context=None):
    return await adapter.query(query="q", context=context, limit=10)


@pytest.mark.asyncio
async def test_original_value_and_flag_preserved():
    raw = {"data": [_entry(Value="123.4", Flag="A", **{"Flag Description": "Official data"})]}
    res = await _query(_adapter(raw))
    item = res["results"][0]
    assert "123.4" in item["content"]
    assert item["metadata"]["flag"] == "A"
    assert item["metadata"]["flag_description"] == "Official data"


@pytest.mark.asyncio
@pytest.mark.parametrize("flag", ["A", "E", "F", "N", "X"])
async def test_raw_flag_and_description_preserved(flag):
    desc = "source provided description"
    raw = {"data": [_entry(Value="10", Flag=flag, **{"Flag Description": desc})]}
    res = await _query(_adapter(raw))
    item = res["results"][0]
    assert item["metadata"]["flag"] == flag
    assert item["metadata"]["flag_description"] == desc
    # No invented semantic classification beyond what the source description says.
    for word in ("Estimated", "Forecast", "Confidential", "Imputed"):
        assert word not in item["content"]


@pytest.mark.asyncio
async def test_zero_integer_is_not_missing():
    raw = {"data": [_entry(Value=0)]}
    res = await _query(_adapter(raw))
    item = res["results"][0]
    assert "0" in item["content"]
    assert item["confidence"] == pytest.approx(0.95)


@pytest.mark.asyncio
@pytest.mark.parametrize("value", [None, ""])
async def test_missing_like_values_lower_confidence(value):
    raw = {"data": [_entry(Value=value)]}
    res = await _query(_adapter(raw))
    item = res["results"][0]
    assert item["confidence"] <= 0.70
    assert "None" not in item["content"]


@pytest.mark.asyncio
async def test_flag_with_unavailable_description_not_confirmed_number():
    raw = {"data": [_entry(Value=None, Flag="N", **{"Flag Description": "not available"})]}
    res = await _query(_adapter(raw))
    item = res["results"][0]
    assert item["metadata"]["flag"] == "N"
    assert "not available" in item["content"]
    assert item["confidence"] <= 0.70


@pytest.mark.asyncio
async def test_flag_metadata_reaches_orchestrator():
    raw = {"data": [_entry(Value="5", Flag="E", **{"Flag Description": "estimated by source"})]}
    registry = KnowledgeProviderRegistry()
    await registry.register(_adapter(raw))
    config = types.SimpleNamespace(
        KNOWLEDGE_ORCHESTRATION_DEDUP_ENABLED=True,
        KNOWLEDGE_ORCHESTRATION_CONFLICT_STRATEGY="latest_official_wins",
    )
    orch = KnowledgeOrchestrator(registry=registry, config=config)
    out = await orch.orchestrate(query="agriculture production", limit=10)
    assert out["results"], "expected at least one result"
    item = out["results"][0]
    assert item["metadata"]["flag"] == "E"
    assert item["metadata"]["flag_description"] == "estimated by source"


@pytest.mark.asyncio
@pytest.mark.parametrize("value", ["0", 0.0])
async def test_zero_string_and_float_preserved(value):
    raw = {"data": [_entry(Value=value)]}
    res = await _query(_adapter(raw))
    item = res["results"][0]
    assert ("0" in item["content"]) or ("0.0" in item["content"])
    assert item["confidence"] == pytest.approx(0.95)


# ========== Data quality status distinction (T-012 gap) ==========
# These tests assert a descriptive metadata field (data_quality_status) that
# lets consumers distinguish available / flagged / unavailable results without
# relying on numeric confidence alone. Production does not set it yet, so these
# tests are expected to FAIL and document the gap (no production fix here).

@pytest.mark.asyncio
async def test_data_quality_status_available():
    raw = {"data": [_entry(Value="10")]}
    res = await _query(_adapter(raw))
    meta = res["results"][0]["metadata"]
    assert meta.get("data_quality_status") == "available"


@pytest.mark.asyncio
@pytest.mark.parametrize("flag", ["E", "F", "N", "X"])
async def test_data_quality_status_flagged(flag):
    raw = {"data": [_entry(Value="10", Flag=flag, **{"Flag Description": "source note"})]}
    res = await _query(_adapter(raw))
    meta = res["results"][0]["metadata"]
    assert meta.get("data_quality_status") in ("flagged", "uncertain")
    assert meta.get("flag") == flag
    assert meta.get("flag_description") == "source note"


@pytest.mark.asyncio
@pytest.mark.parametrize("value", [None, ""])
async def test_data_quality_status_unavailable(value):
    raw = {"data": [_entry(Value=value)]}
    res = await _query(_adapter(raw))
    meta = res["results"][0]["metadata"]
    assert meta.get("data_quality_status") == "unavailable"


@pytest.mark.asyncio
async def test_unavailable_flagged_not_confirmed_number():
    raw = {"data": [_entry(Value=None, Flag="N", **{"Flag Description": "not available"})]}
    res = await _query(_adapter(raw))
    meta = res["results"][0]["metadata"]
    assert "data_quality_status" in meta
    assert "value" in meta
    assert meta["data_quality_status"] == "unavailable"
    # Must not be presented as a confirmed usable number.
    assert meta["value"] is None


@pytest.mark.asyncio
async def test_quality_status_reaches_orchestrator():
    raw = {"data": [_entry(Value="5", Flag="E", **{"Flag Description": "estimated by source"})]}
    registry = KnowledgeProviderRegistry()
    await registry.register(_adapter(raw))
    config = types.SimpleNamespace(
        KNOWLEDGE_ORCHESTRATION_DEDUP_ENABLED=True,
        KNOWLEDGE_ORCHESTRATION_CONFLICT_STRATEGY="latest_official_wins",
    )
    orch = KnowledgeOrchestrator(registry=registry, config=config)
    out = await orch.orchestrate(query="agriculture production", limit=10)
    assert out["results"]
    meta = out["results"][0]["metadata"]
    assert meta.get("data_quality_status") in ("flagged", "uncertain")
    assert meta.get("flag") == "E"
