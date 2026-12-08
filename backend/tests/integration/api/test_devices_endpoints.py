from collections.abc import AsyncGenerator
from uuid import uuid4

import httpx
import pytest
from fastapi import status
from sqlalchemy.ext.asyncio import (
    AsyncSession,
    async_sessionmaker,
    create_async_engine,
)
from sqlalchemy.pool import StaticPool

from src.contexts.iam.security.tokens import create_access_token
from src.core.database.base_model import Base
from src.core.database.session import get_db_session, get_read_db_session
from src.main import app


@pytest.fixture
async def test_session_factory() -> AsyncGenerator[async_sessionmaker[AsyncSession], None]:
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )

    from sqlalchemy import event

    @event.listens_for(engine.sync_engine, "connect")
    def receive_connect(dbapi_connection, connection_record):
        dbapi_connection.create_function(
            "to_tsvector", 2, lambda lang, text: text, deterministic=True
        )

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    factory = async_sessionmaker(
        bind=engine,
        class_=AsyncSession,
        expire_on_commit=False,
    )

    yield factory

    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.drop_all)
    await engine.dispose()


@pytest.fixture
def override_get_db(test_session_factory: async_sessionmaker[AsyncSession]):
    async def _get_test_session():
        async with test_session_factory() as session:
            yield session

    app.dependency_overrides[get_db_session] = _get_test_session
    app.dependency_overrides[get_read_db_session] = _get_test_session
    yield
    app.dependency_overrides.clear()


def generate_token(role: str, org_id: str) -> str:
    payload = {
        "sub": str(uuid4()),
        "email": "test@test.com",
        "role": role,
        "organization_id": org_id,
    }
    return create_access_token(payload)


@pytest.mark.asyncio
async def test_create_and_list_device(override_get_db):
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        # Create
        payload = {
            "name": "Router Test",
            "ip_address": "192.168.1.1",
            "port": 22,
            "protocol": "ssh",
            "category": "ROUTER",
        }
        resp = await client.post("/api/v1/devices/", json=payload, headers=headers)
        assert resp.status_code == status.HTTP_201_CREATED
        data = resp.json()
        assert data["name"] == "Router Test"
        assert data["ip_address"] == "192.168.1.1"
        device_id = data["id"]

        # List
        resp = await client.get("/api/v1/devices/", headers=headers)
        assert resp.status_code == status.HTTP_200_OK
        list_data = resp.json()
        assert list_data["total"] == 1
        assert list_data["items"][0]["name"] == "Router Test"

        # Detail
        resp = await client.get(f"/api/v1/devices/{device_id}", headers=headers)
        assert resp.status_code == status.HTTP_200_OK
        assert resp.json()["port"] == 22


@pytest.mark.asyncio
async def test_list_devices_with_filters(override_get_db):
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        # Create 2 devices
        await client.post(
            "/api/v1/devices/",
            json={
                "name": "Core-Router",
                "ip_address": "10.0.1.1",
                "port": 0,
                "protocol": "icmp",
                "category": "ROUTER",
            },
            headers=headers,
        )
        await client.post(
            "/api/v1/devices/",
            json={
                "name": "App-Server",
                "ip_address": "192.168.1.50",
                "port": 80,
                "protocol": "http",
                "category": "SERVER",
            },
            headers=headers,
        )

        # 1. Search by name/IP
        resp_search = await client.get("/api/v1/devices/?search=Core", headers=headers)
        assert resp_search.status_code == status.HTTP_200_OK
        assert resp_search.json()["total"] == 1
        assert resp_search.json()["items"][0]["name"] == "Core-Router"

        # 2. Protocol case-insensitive (ICMP uppercase should match icmp)
        resp_proto = await client.get("/api/v1/devices/?protocol=ICMP", headers=headers)
        assert resp_proto.status_code == status.HTTP_200_OK
        assert resp_proto.json()["total"] == 1
        assert resp_proto.json()["items"][0]["name"] == "Core-Router"

        # 3. Category case-insensitive
        resp_cat = await client.get("/api/v1/devices/?category=server", headers=headers)
        assert resp_cat.status_code == status.HTTP_200_OK
        assert resp_cat.json()["total"] == 1
        assert resp_cat.json()["items"][0]["name"] == "App-Server"

        # 4. Health status alias (health_status=UP)
        resp_status = await client.get("/api/v1/devices/?health_status=UP", headers=headers)
        assert resp_status.status_code == status.HTTP_200_OK
        assert resp_status.json()["total"] == 2


@pytest.mark.asyncio
async def test_search_device(override_get_db):
    org_id = str(uuid4())
    token = generate_token("NOC_OPERATOR", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        payload = {
            "name": "Switch Luanda",
            "ip_address": "10.0.0.1",
            "port": 22,
            "protocol": "ssh",
            "category": "SWITCH",
        }
        await client.post("/api/v1/devices/", json=payload, headers=headers)

        resp = await client.get("/api/v1/devices/search?q=Luanda", headers=headers)
        assert resp.status_code == status.HTTP_200_OK
        assert resp.json()["total"] == 1
        assert resp.json()["items"][0]["name"] == "Switch Luanda"


@pytest.mark.asyncio
async def test_create_device_with_camelcase_and_snmp_config(override_get_db):
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        # 1. Cadastro via camelCase com SNMP (port 0 resolvido para 161)
        payload = {
            "name": "BGP Edge Core",
            "hostname": "bgp-core.isp.ao",
            "ipAddress": "196.223.10.1",
            "port": 0,
            "protocol": "SNMP",
            "category": "FIREWALL",
            "intervalSeconds": 15,
            "snmpConfig": {
                "version": "v3",
                "port": 161,
                "username": "snmp_user",
                "securityLevel": "authPriv",
                "authProtocol": "SHA256",
                "authPassword": "auth_password_123",
                "privProtocol": "AES128",
                "privPassword": "priv_password_123",
            },
        }
        resp = await client.post("/api/v1/devices/", json=payload, headers=headers)
        assert resp.status_code == status.HTTP_201_CREATED
        data = resp.json()
        assert data["name"] == "BGP Edge Core"
        assert data["hostname"] == "bgp-core.isp.ao"
        assert data["ip_address"] == "196.223.10.1"
        assert data["port"] == 161
        assert data["category"] == "FIREWALL"
        assert data["protocol"] == "SNMP"


@pytest.mark.asyncio
async def test_test_probe_endpoint(override_get_db):
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        # Sonda TCP local (porta fechada ou loopback)
        payload = {
            "ipAddress": "127.0.0.1",
            "port": 65530,
            "protocol": "TCP",
            "timeoutMs": 1000,
        }
        resp = await client.post("/api/v1/devices/test-probe", json=payload, headers=headers)
        assert resp.status_code == status.HTTP_200_OK
        data = resp.json()
        assert "status" in data
        assert "success" in data
        assert "latencyMs" in data
        assert "message" in data


@pytest.mark.asyncio
async def test_create_device_super_admin_with_payload_org(override_get_db):
    """Valida que SUPER_ADMIN sem organization_id pode cadastrar ativo informando a organização no payload."""
    target_org_id = str(uuid4())
    payload_jwt = {
        "sub": str(uuid4()),
        "email": "superadmin@infrawatch.ao",
        "role": "SUPER_ADMIN",
        "organization_id": None,
    }
    token = create_access_token(payload_jwt)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        device_payload = {
            "name": "NOC Global Switch",
            "ipAddress": "10.50.0.1",
            "protocol": "ICMP",
            "category": "SWITCH",
            "intervalSeconds": 60,
            "organizationId": target_org_id,
        }
        resp = await client.post("/api/v1/devices/", json=device_payload, headers=headers)
        assert resp.status_code == status.HTTP_201_CREATED
        data = resp.json()
        assert data["name"] == "NOC Global Switch"
        assert data["organization_id"] == target_org_id


@pytest.mark.asyncio
async def test_probe_device_on_demand_endpoint(override_get_db):
    """Valida o endpoint POST /api/v1/devices/{device_id}/probe para sonda on-demand."""
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        device_payload = {
            "name": "Probe Target Device",
            "ipAddress": "127.0.0.1",
            "port": 65530,
            "protocol": "TCP",
            "category": "SERVER",
            "intervalSeconds": 60,
        }
        create_resp = await client.post("/api/v1/devices/", json=device_payload, headers=headers)
        assert create_resp.status_code == status.HTTP_201_CREATED
        device_id = create_resp.json()["id"]

        probe_resp = await client.post(f"/api/v1/devices/{device_id}/probe", headers=headers)
        assert probe_resp.status_code == status.HTTP_200_OK
        data = probe_resp.json()
        assert "success" in data
        assert "rttMs" in data
        assert "packetLossPct" in data
        assert "packetsSent" in data
        assert "packetsReceived" in data


@pytest.mark.asyncio
async def test_get_device_interfaces_endpoint(override_get_db):
    """Valida o endpoint GET /api/v1/devices/{device_id}/interfaces para recuperacao de interfaces."""
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        # 1. Dispositivo categoria SWITCH
        switch_payload = {
            "name": "Core Optical Switch",
            "ipAddress": "10.0.1.1",
            "protocol": "ICMP",
            "category": "SWITCH",
            "intervalSeconds": 60,
        }
        switch_resp = await client.post("/api/v1/devices/", json=switch_payload, headers=headers)
        assert switch_resp.status_code == status.HTTP_201_CREATED
        switch_id = switch_resp.json()["id"]

        interfaces_resp = await client.get(
            f"/api/v1/devices/{switch_id}/interfaces", headers=headers
        )
        assert interfaces_resp.status_code == status.HTTP_200_OK
        interfaces = interfaces_resp.json()
        assert len(interfaces) == 24
        assert interfaces[0]["portName"] == "100GE0/0/1"
        assert interfaces[0]["speed"] == "25GE SFP28"

        # 2. Dispositivo categoria CONTAINER
        server_payload = {
            "name": "App Container Node",
            "ipAddress": "172.18.0.5",
            "protocol": "DOCKER",
            "category": "CONTAINER",
            "intervalSeconds": 30,
        }
        server_resp = await client.post("/api/v1/devices/", json=server_payload, headers=headers)
        assert server_resp.status_code == status.HTTP_201_CREATED
        server_id = server_resp.json()["id"]

        server_interfaces_resp = await client.get(
            f"/api/v1/devices/{server_id}/interfaces", headers=headers
        )
        assert server_interfaces_resp.status_code == status.HTTP_200_OK
        server_interfaces = server_interfaces_resp.json()
        assert len(server_interfaces) == 1
        assert server_interfaces[0]["portName"] == "eth0"


@pytest.mark.asyncio
async def test_get_device_metrics_endpoint(override_get_db):
    """Valida o endpoint GET /api/v1/devices/{device_id}/metrics."""
    org_id = str(uuid4())
    token = generate_token("ORG_ADMIN", org_id)
    headers = {"Authorization": f"Bearer {token}"}

    async with httpx.AsyncClient(
        transport=httpx.ASGITransport(app=app), base_url="http://test"
    ) as client:
        server_payload = {
            "name": "Metrics Node",
            "ipAddress": "192.168.10.15",
            "protocol": "ICMP",
            "category": "SERVER",
            "intervalSeconds": 30,
        }
        resp = await client.post("/api/v1/devices/", json=server_payload, headers=headers)
        assert resp.status_code == status.HTTP_201_CREATED
        device_id = resp.json()["id"]

        metrics_resp = await client.get(
            f"/api/v1/devices/{device_id}/metrics?period=24h", headers=headers
        )
        assert metrics_resp.status_code == status.HTTP_200_OK
        metrics = metrics_resp.json()
        assert metrics["period"] == "24h"
        assert "buckets" in metrics
        assert "summary" in metrics
