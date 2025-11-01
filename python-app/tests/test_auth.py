import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient
from unittest.mock import patch
from app.middleware.auth import verifyToken, requiredRole
from app.routes.api import router


# Create test FastAPI app
app = FastAPI()
app.include_router(router, prefix="/api")

client = TestClient(app)


class TestAuthMiddleware:
    """Unit Tests — Token Validation & Role-based Access"""

    @patch('app.middleware.auth.auth.verify_id_token')
    def test_should_return_401_if_token_is_missing(self, mock_verify):
        """Test 1: should return 401 if token is missing"""
        response = client.get("/api/protected")
        
        assert response.status_code == 401
        assert response.json()["detail"] == "Missing or invalid token"
        mock_verify.assert_not_called()

    @patch('app.middleware.auth.auth.verify_id_token')
    def test_should_authenticate_if_token_is_valid(self, mock_verify):
        """Test 2: should call next if token is valid"""
        # Mock Firebase verification to return user data
        mock_verify.return_value = {
            "uid": "user123",
            "role": "admin"
        }
        
        response = client.get(
            "/api/protected",
            headers={"Authorization": "Bearer validToken"}
        )
        
        assert response.status_code == 200
        mock_verify.assert_called_once_with("validToken")
        assert response.json()["user"]["uid"] == "user123"
        assert response.json()["user"]["role"] == "admin"

    @patch('app.middleware.auth.auth.verify_id_token')
    def test_should_return_401_if_firebase_verification_fails(self, mock_verify):
        """Test 3: should return 401 if Firebase verification fails"""
        # Mock Firebase verification to raise an error
        mock_verify.side_effect = Exception("Invalid token")
        
        response = client.get(
            "/api/protected",
            headers={"Authorization": "Bearer invalidToken"}
        )
        
        assert response.status_code == 401
        assert "Token verification failed" in response.json()["detail"]

    @patch('app.middleware.auth.auth.verify_id_token')
    def test_should_allow_access_if_user_has_allowed_role(self, mock_verify):
        """Test 4: should call next if user has allowed role"""
        mock_verify.return_value = {
            "uid": "admin123",
            "role": "admin"
        }
        
        response = client.get(
            "/api/admin",
            headers={"Authorization": "Bearer adminToken"}
        )
        
        assert response.status_code == 200
        assert response.json()["message"] == "Admin access granted."

    @patch('app.middleware.auth.auth.verify_id_token')
    def test_should_return_403_if_user_role_is_not_allowed(self, mock_verify):
        """Test 5: should return 403 if user role is not allowed"""
        mock_verify.return_value = {
            "uid": "guest123",
            "role": "guest"
        }
        
        response = client.get(
            "/api/admin",
            headers={"Authorization": "Bearer guestToken"}
        )
        
        assert response.status_code == 403
        assert "Forbidden: Insufficient role" in response.json()["detail"]

    @patch('app.middleware.auth.auth.verify_id_token')
    def test_should_return_403_if_user_has_no_role(self, mock_verify):
        """Test 6: should return 403 if user has no role"""
        # User with no role field
        mock_verify.return_value = {
            "uid": "user123"
            # No role field
        }
        
        response = client.get(
            "/api/admin",
            headers={"Authorization": "Bearer userToken"}
        )
        
        assert response.status_code == 403
        assert "Forbidden: Insufficient role" in response.json()["detail"]