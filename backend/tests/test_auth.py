"""Tests for authentication endpoints: signup, signin, signout."""

import pytest
from fastapi.testclient import TestClient

from tests.conftest import VALID_EMAIL, VALID_PASSWORD


class TestSignUp:
    """POST /api/auth/signup tests."""

    def test_signup_success(self, client: TestClient) -> None:
        response = client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        assert response.status_code == 201
        data = response.json()
        assert "token" in data
        assert data["token_type"] == "bearer"

    def test_signup_duplicate_email(self, client: TestClient) -> None:
        client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        response = client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        assert response.status_code == 409
        assert "already registered" in response.json()["detail"]

    def test_signup_invalid_email(self, client: TestClient) -> None:
        response = client.post(
            "/api/auth/signup",
            json={"email": "not-an-email", "password": VALID_PASSWORD},
        )
        assert response.status_code == 422

    def test_signup_short_password(self, client: TestClient) -> None:
        response = client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": "short"},
        )
        assert response.status_code == 422


class TestSignIn:
    """POST /api/auth/signin tests."""

    def test_signin_success(self, client: TestClient) -> None:
        client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        response = client.post(
            "/api/auth/signin",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        assert response.status_code == 200
        assert "token" in response.json()

    def test_signin_wrong_password(self, client: TestClient) -> None:
        client.post(
            "/api/auth/signup",
            json={"email": VALID_EMAIL, "password": VALID_PASSWORD},
        )
        response = client.post(
            "/api/auth/signin",
            json={"email": VALID_EMAIL, "password": "wrongpassword1"},
        )
        assert response.status_code == 401

    def test_signin_nonexistent_user(self, client: TestClient) -> None:
        response = client.post(
            "/api/auth/signin",
            json={"email": "nobody@example.com", "password": VALID_PASSWORD},
        )
        assert response.status_code == 401


class TestSignOut:
    """POST /api/auth/signout tests."""

    def test_signout_returns_ok(self, client: TestClient) -> None:
        response = client.post("/api/auth/signout")
        assert response.status_code == 200
