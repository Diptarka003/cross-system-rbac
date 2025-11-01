import sys, os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

import pytest
from fastapi.testclient import TestClient
from unittest.mock import patch
from fastapi import status
from main import app

client = TestClient(app)

# ✅ Base prefix (set in settings.API_PREFIX)
API_PREFIX = "/api/v1"  # change this if your prefix is different


# -----------------------------
# 🧪 TESTS FOR TOKEN VALIDATION
# -----------------------------
@patch("app.firebase_admin.auth.verify_id_token")
@pytest.mark.asyncio
async def test_protected_valid_token(mock_verify):
    mock_verify.return_value = {"uid": "user123", "role": "admin"}

    res = client.get(f"{API_PREFIX}/protected", headers={"Authorization": "Bearer validToken"})

    assert res.status_code == status.HTTP_200_OK
    assert res.json()["user"]["role"] == "admin"


@pytest.mark.asyncio
async def test_protected_missing_token():
    res = client.get(f"{API_PREFIX}/protected")
    assert res.status_code == status.HTTP_401_UNAUTHORIZED
    assert "Missing or invalid token" in res.text


@patch("app.firebase_admin.auth.verify_id_token")
@pytest.mark.asyncio
async def test_protected_invalid_token(mock_verify):
    mock_verify.side_effect = Exception("Invalid token")
    res = client.get(f"{API_PREFIX}/protected", headers={"Authorization": "Bearer invalidToken"})
    assert res.status_code == status.HTTP_401_UNAUTHORIZED
    assert "Token verification failed" in res.text


# -------------------------------------
# 🧪 TESTS FOR ROLE-BASED ACCESS CONTROL
# -------------------------------------
@patch("app.firebase_admin.auth.verify_id_token")
@pytest.mark.asyncio
async def test_editor_access_with_admin_role(mock_verify):
    mock_verify.return_value = {"uid": "user123", "role": "admin"}

    res = client.get(f"{API_PREFIX}/editor", headers={"Authorization": "Bearer validToken"})
    assert res.status_code == status.HTTP_200_OK
    assert "Editor access granted" in res.text


@patch("app.firebase_admin.auth.verify_id_token")
@pytest.mark.asyncio
async def test_editor_access_with_user_role(mock_verify):
    mock_verify.return_value = {"uid": "user456", "role": "user"}

    res = client.get(f"{API_PREFIX}/editor", headers={"Authorization": "Bearer validToken"})
    assert res.status_code == status.HTTP_403_FORBIDDEN
    assert "Forbidden" in res.text


@patch("app.firebase_admin.auth.verify_id_token")
@pytest.mark.asyncio
async def test_admin_access_with_admin_role(mock_verify):
    mock_verify.return_value = {"uid": "admin001", "role": "admin"}

    res = client.get(f"{API_PREFIX}/admin", headers={"Authorization": "Bearer validToken"})
    assert res.status_code == status.HTTP_200_OK
    assert "Admin access granted" in res.text


@patch("app.firebase_admin.auth.verify_id_token")
@pytest.mark.asyncio
async def test_admin_access_with_editor_role(mock_verify):
    mock_verify.return_value = {"uid": "editor001", "role": "editor"}

    res = client.get(f"{API_PREFIX}/admin", headers={"Authorization": "Bearer validToken"})
    assert res.status_code == status.HTTP_403_FORBIDDEN
    assert "Forbidden" in res.text


# -----------------------------
# 🧪 TESTS FOR PUBLIC ROUTE
# -----------------------------
@pytest.mark.asyncio
async def test_public_route():
    res = client.get(f"{API_PREFIX}/public")
    assert res.status_code == status.HTTP_200_OK
    assert "Welcome! This route is public." in res.text
