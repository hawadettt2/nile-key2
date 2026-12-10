import json
from unittest.mock import AsyncMock, patch

import pytest
from starlette.websockets import WebSocketDisconnect

import main
from app.agent.schemas.session import SessionCreateRequest
from app.agent.session.manager import SessionManager
from app.core.database import get_db


def _register_and_login(client, role="owner"):
    import uuid
    uname = f"u_{uuid.uuid4().hex[:10]}"
    email = f"{uname}@example.com"
    pw = "TestUserPass123!"
    r = client.post("/api/v1/auth/register", json={
        "email": email, "username": uname, "password": pw, "full_name": "Test User",
    })
    assert r.status_code in (200, 201), r.text
    conn = get_db()
    row = conn.execute("SELECT id FROM users WHERE username = ?", (uname,)).fetchone()
    conn.close()
    uid = row[0]
    owner = client.post("/api/v1/auth/login", json={"username": "owner", "password": "TestOwnerPass123!"})
    owner_token = owner.json()["access_token"]
    client.post(f"/api/v1/users/{uid}/approve?role={role}",
                headers={"Authorization": f"Bearer {owner_token}"})
    login = client.post("/api/v1/auth/login", json={"username": uname, "password": pw})
    return login.json()["access_token"]


def _make_session(user_id):
    sm = SessionManager(get_db)
    return sm.create_session(SessionCreateRequest(user_id=user_id, metadata={"avatar": True})).session_id


def _auth_msg(token, session_id=None):
    d = {"type": "auth", "token": token}
    if session_id:
        d["session_id"] = session_id
    return json.dumps(d)


def _me_id(client, token):
    return client.get("/api/v1/auth/me", headers={"Authorization": f"Bearer {token}"}).json()["id"]


def _recv_response(ws):
    while True:
        m = ws.receive_json()
        if m.get("type") == "response":
            return m


def _recv_final(ws):
    while True:
        m = ws.receive_json()
        if m.get("type") in ("response", "error"):
            return m


# AC1: two concurrent connections reach ready
def test_ac1_two_concurrent_connections_ready(client):
    token = _register_and_login(client)
    with client.websocket_connect("/ws/avatar") as ws1:
        ws1.send_text(_auth_msg(token))
        r1 = ws1.receive_json()
        with client.websocket_connect("/ws/avatar") as ws2:
            ws2.send_text(_auth_msg(token))
            r2 = ws2.receive_json()
    assert r1["type"] == "avatar_state" and r1["state"] == "ready"
    assert r2["type"] == "avatar_state" and r2["state"] == "ready"


# AC2: valid token + independent session ids; invalid token rejected
def test_ac2_auth_and_independent_sessions(client):
    token = _register_and_login(client)
    uid = _me_id(client, token)
    sid_a, sid_b = _make_session(uid), _make_session(uid)
    assert sid_a != sid_b
    with client.websocket_connect("/ws/avatar") as ws1:
        ws1.send_text(_auth_msg(token, sid_a))
        r1 = ws1.receive_json()
        with client.websocket_connect("/ws/avatar") as ws2:
            ws2.send_text(_auth_msg(token, sid_b))
            r2 = ws2.receive_json()
    assert r1["session_id"] == sid_a
    assert r2["session_id"] == sid_b

    with client.websocket_connect("/ws/avatar") as ws_bad:
        ws_bad.send_text(_auth_msg("not.a.valid.token"))
        err = ws_bad.receive_json()
        assert err.get("type") == "error"


# AC3: interleaved messages independent (execute_text_intent mocked)
def test_ac3_interleaved_messages_independent(client):
    token = _register_and_login(client)
    uid = _me_id(client, token)
    sid_a, sid_b = _make_session(uid), _make_session(uid)

    async def fake_intent(text, session_id, user_id):
        return {"echo": session_id, "text": text}

    with patch("app.routers.avatar_ws.execute_text_intent", side_effect=fake_intent):
        with client.websocket_connect("/ws/avatar") as ws1:
            ws1.send_text(_auth_msg(token, sid_a))
            ws1.receive_json()
            with client.websocket_connect("/ws/avatar") as ws2:
                ws2.send_text(_auth_msg(token, sid_b))
                ws2.receive_json()

                ws1.send_text(json.dumps({"type": "text", "text": "msg-A"}))
                resp_a1 = _recv_response(ws1)
                ws2.send_text(json.dumps({"type": "text", "text": "msg-B"}))
                resp_b1 = _recv_response(ws2)

    assert json.loads(resp_a1["text"])["echo"] == sid_a
    assert json.loads(resp_b1["text"])["echo"] == sid_b
    assert json.loads(resp_a1["text"])["text"] == "msg-A"
    assert json.loads(resp_b1["text"])["text"] == "msg-B"


# AC4: real execute_text_intent + real Memory/DB/SessionManager; only LLM mocked
def test_ac4_memory_context_isolation(client):
    token = _register_and_login(client)
    uid = _me_id(client, token)
    sid_a, sid_b = _make_session(uid), _make_session(uid)

    import asyncio
    from app.agent.memory.sqlite_provider import create_memory_provider

    async def _seed():
        mp = create_memory_provider()
        await mp.store(uid, sid_a, "execution_outcome", "CONTENT_A_SECRET")
        await mp.store(uid, sid_b, "execution_outcome", "CONTENT_B_SECRET")

    asyncio.get_event_loop().run_until_complete(_seed())

    class _CaptureReasoning:
        def __init__(self):
            self.captured = {}

        async def reason(self, session_id, request):
            self.captured[session_id] = request
            raise RuntimeError("stop-after-memory")

    import app.routers.avatar_ws as _aw
    _aw._memory_provider = None

    fake = _CaptureReasoning()
    prev = getattr(main.app.state, "reasoning_engine", None)
    main.app.state.reasoning_engine = fake
    try:
        with client.websocket_connect("/ws/avatar") as ws1:
            ws1.send_text(_auth_msg(token, sid_a))
            ws1.receive_json()
            ws1.send_text(json.dumps({"type": "text", "text": "hello"}))
            _recv_final(ws1)
            with client.websocket_connect("/ws/avatar") as ws2:
                ws2.send_text(_auth_msg(token, sid_b))
                ws2.receive_json()
                ws2.send_text(json.dumps({"type": "text", "text": "hello"}))
                _recv_final(ws2)
    finally:
        main.app.state.reasoning_engine = prev

    ctx_a = json.dumps(fake.captured.get(sid_a, {}), ensure_ascii=False)
    ctx_b = json.dumps(fake.captured.get(sid_b, {}), ensure_ascii=False)
    assert "CONTENT_A_SECRET" in ctx_a
    assert "CONTENT_B_SECRET" not in ctx_a
    assert "CONTENT_B_SECRET" in ctx_b
    assert "CONTENT_A_SECRET" not in ctx_b


# AC5: closing one connection does not affect the other
def test_ac5_disconnect_one_other_continues(client):
    token = _register_and_login(client)
    uid = _me_id(client, token)
    sid_a, sid_b = _make_session(uid), _make_session(uid)

    async def fake_intent(text, session_id, user_id):
        return {"echo": session_id}

    with patch("app.routers.avatar_ws.execute_text_intent", side_effect=fake_intent):
        with client.websocket_connect("/ws/avatar") as ws1:
            ws1.send_text(_auth_msg(token, sid_a))
            ws1.receive_json()
            with client.websocket_connect("/ws/avatar") as ws2:
                ws2.send_text(_auth_msg(token, sid_b))
                ws2.receive_json()
                ws1.close()
                ws2.send_text(json.dumps({"type": "text", "text": "still-alive"}))
                resp = _recv_response(ws2)
    assert json.loads(resp["text"])["echo"] == sid_b
