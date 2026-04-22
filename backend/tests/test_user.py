"""Tests for the user profile endpoint: GET /api/me."""

from fastapi.testclient import TestClient

from tests.conftest import VALID_EMAIL, VALID_PASSWORD


class TestGetMe:
    """GET /api/me tests."""

    def _get_token(self, client: TestClient) -> str:
        """Helper to sign up and return a valid token."""
        response = client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        return response.json()["token"]

    def test_get_me_success(self, client: TestClient) -> None:
        token = self._get_token(client)
        response = client.get(
            "/api/me",
            headers={"Authorization": f"Bearer {token}"},
        )
        assert response.status_code == 200
        data = response.json()
        assert data["email"] == VALID_EMAIL
        assert "id" in data
        assert "created_at" in data

    def test_get_me_no_token(self, client: TestClient) -> None:
        response = client.get("/api/me")
        assert response.status_code == 403

    def test_get_me_invalid_token(self, client: TestClient) -> None:
        response = client.get(
            "/api/me",
            headers={"Authorization": "Bearer invalid.token.here"},
        )
        assert response.status_code == 401
