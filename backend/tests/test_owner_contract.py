"""Use only temporary SQLite and fictional accounts; no provider calls."""
import asyncio
from datetime import datetime, timedelta, timezone
import os
import secrets
import tempfile
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from jose import jwt
from sqlalchemy import select

# Set before app imports. Never use a configured real database for this suite.
_TEMP = tempfile.TemporaryDirectory(prefix="studenthub-test-")
os.environ["DATABASE_URL"] = f"sqlite+aiosqlite:///{Path(_TEMP.name) / 'fixture.db'}"
os.environ["SECRET_KEY"] = secrets.token_urlsafe(48)
os.environ["ENVIRONMENT"] = "testing"

from app.main import app
from app.db.session import engine, AsyncSessionLocal
from app.db.base_class import Base
from app.core import security
from app.core.config import settings
from app.models.user import User

@pytest.fixture(scope="module")
def client():
    async def init():
        async with engine.begin() as conn:
            await conn.run_sync(Base.metadata.create_all)
    asyncio.run(init())
    with TestClient(app) as test_client:
        yield test_client
    asyncio.run(engine.dispose())
    _TEMP.cleanup()

PASSWORD = "fictional-LongPassword-52!"

@pytest.fixture(scope="module")
def accounts(client):
    result = []
    for name in ("alpha", "beta"):
        email = f"{name}@example.org"
        r = client.post("/api/v1/users/register", json={"email": email, "password": PASSWORD, "full_name": f"Example {name}"})
        assert r.status_code == 201, r.text
        assert "hashed_password" not in r.json()
        assert r.json()["is_superuser"] is False
        login = client.post("/api/v1/login/access-token", data={"username": email, "password": PASSWORD})
        assert login.status_code == 200, login.text
        result.append((r.json()["id"], {"Authorization": f"Bearer {login.json()['access_token']}"}))
    return result

def test_health_and_root(client):
    assert client.get("/").status_code == 200
    r = client.get("/health")
    assert r.status_code == 200
    assert r.json()["services"]["database"] == "up"

def test_unregistered_invalid_and_expired_tokens(client):
    path="/api/v1/planner/"
    assert client.get(path).status_code == 401
    assert client.get(path, headers={"Authorization":"Bearer invalid"}).status_code == 401
    assert client.get(path, headers={"Authorization":f"Bearer {security.create_access_token(999999)}"}).status_code == 401
    expired = security.create_access_token(1, timedelta(seconds=-1))
    assert client.get(path, headers={"Authorization":f"Bearer {expired}"}).status_code == 401
    missing_exp = jwt.encode({"sub":"1"},settings.SECRET_KEY,algorithm="HS256")
    assert client.get(path, headers={"Authorization":f"Bearer {missing_exp}"}).status_code == 401

def test_registration_cannot_set_role_or_account_id(client):
    r=client.post("/api/v1/users/register",json={"email":"privilege@example.org","password":PASSWORD,"is_superuser":True})
    assert r.status_code == 422 and "privilege@example.org" not in r.text
    assert client.post("/api/v1/users/register",json={"email":"short@example.org","password":"short"}).status_code == 422

def test_real_owner_operations_and_dashboard(client, accounts):
    (aid,a),(bid,b)=accounts
    due=(datetime.now(timezone.utc)+timedelta(days=1)).isoformat()
    r=client.post("/api/v1/planner/",json={"title":"Synthetic A task","due_date":due},headers=a)
    assert r.status_code == 201, r.text
    task=r.json(); assert task["owner_id"]==aid
    assert client.post("/api/v1/planner/",json={"title":"Synthetic B task"},headers=b).status_code==201
    assert [x["title"] for x in client.get("/api/v1/planner/",headers=a).json()]==["Synthetic A task"]
    assert [x["title"] for x in client.get("/api/v1/planner/",headers=b).json()]==["Synthetic B task"]
    path=f"/api/v1/planner/{task['id']}"
    assert client.get(path,headers=b).status_code==404
    assert client.patch(path,headers=b,json={"is_completed":True}).status_code==404
    assert client.delete(path,headers=b).status_code==404
    assert client.get(path,headers=a).status_code==200
    stats=client.get("/api/v1/dashboard/stats",headers=a).json()
    assert stats["pending_tasks"]==1 and stats["tasks_due_next_7_days"]==1
    assert stats["gpa"] is None and stats["study_hours"] is None
    assert stats["source"]=="authenticated_owner_tasks"
    other=client.get("/api/v1/dashboard/stats",headers=b).json()
    assert other["pending_tasks"]==1 and other["tasks_due_next_7_days"]==0
    assert client.patch(path,headers=a,json={"is_completed":True}).json()["is_completed"] is True
    assert client.get("/api/v1/dashboard/stats",headers=a).json()["completed_tasks"]==1
    assert client.delete(path,headers=a).status_code==204
    assert client.get(path,headers=a).status_code==404
    assert client.get("/api/v1/dashboard/stats",headers=b).json()["pending_tasks"]==1

@pytest.mark.parametrize("payload",[
    {"title":"Injected","owner_id":123},
    {"title":" "},
    {"title":"x"*201},
    {"title":"Timezone missing","due_date":"2027-01-03T12:00:00"},
    {"title":"Valid","description":"x"*2001}
])
def test_invalid_task_fields_are_rejected(client,accounts,payload):
    r=client.post("/api/v1/planner/",json=payload,headers=accounts[0][1])
    assert r.status_code==422
    assert r.json()=={"detail":"Invalid request fields"}

@pytest.mark.parametrize("query",["skip=-1","limit=101","limit=0"])
def test_bounded_pagination(client,accounts,query):
    assert client.get("/api/v1/planner/?"+query,headers=accounts[0][1]).status_code==422

@pytest.mark.parametrize("path",["knowledge/upload","knowledge/search","assistant/chat","integrations/google/connect","integrations/github/connect"])
def test_private_provider_features_fail_closed(client,accounts,path):
    assert client.post("/api/v1/"+path).status_code==401
    assert client.post("/api/v1/"+path,headers=accounts[0][1]).status_code==503

def test_no_public_websocket_broadcast(client):
    from starlette.websockets import WebSocketDisconnect
    with pytest.raises(WebSocketDisconnect):
        with client.websocket_connect("/api/v1/chat/ws/42"):
            pytest.fail("Unauthenticated chat must never connect")

def test_integrations_not_invented(client,accounts):
    assert client.get("/api/v1/integrations/",headers=accounts[0][1]).json()==[]

def test_default_credentials_rejected(client):
    assert client.post("/api/v1/login/access-token",data={"username":"admin@studenthub.com","password":"admin123"}).status_code==400

def test_inactive_account_revokes_existing_token(client,accounts):
    uid,headers=accounts[0]
    async def deactivate():
        async with AsyncSessionLocal() as db:
            user=(await db.execute(select(User).where(User.id==uid))).scalar_one()
            assert user.hashed_password != PASSWORD
            user.is_active=False
            await db.commit()
    asyncio.run(deactivate())
    assert client.get("/api/v1/planner/",headers=headers).status_code==403
    assert client.get("/api/v1/dashboard/stats",headers=headers).status_code==403

def test_private_payload_not_reflected_in_validation_or_logs(client, accounts, caplog):
    secret = "fictional-sensitive-marker-42"
    r = client.post("/api/v1/planner/", json={"title":secret,"unrecognized":secret}, headers=accounts[1][1])
    assert r.status_code == 422
    assert secret not in r.text and secret not in caplog.text

def test_known_disabled_modules_do_not_connect():
    from app.services.rag_service import rag_service
    from app.services.ai_service import ai_service
    from app.core.vectordb import vectordb
    with pytest.raises(RuntimeError, match="unavailable"):
        asyncio.run(rag_service.search("Synthetic question"))
    with pytest.raises(RuntimeError, match="unavailable"):
        asyncio.run(ai_service.run_agent("Synthetic question"))
    with pytest.raises(RuntimeError, match="unavailable"):
        vectordb.query("Synthetic question")
