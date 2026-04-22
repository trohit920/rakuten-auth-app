"""Unit tests for the security module: hashing and JWT functions."""

from app.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


class TestPasswordHashing:
    """Password hash and verify tests."""

    def test_hash_and_verify(self) -> None:
        plain = "mysecretpassword"
        hashed = hash_password(plain)
        assert hashed != plain
        assert verify_password(plain, hashed)

    def test_wrong_password_fails(self) -> None:
        hashed = hash_password("correctpassword")
        assert not verify_password("wrongpassword", hashed)


class TestJWT:
    """JWT creation and decoding tests."""

    def test_roundtrip(self) -> None:
        token = create_access_token(user_id=42)
        decoded_id = decode_access_token(token)
        assert decoded_id == 42

    def test_invalid_token_returns_none(self) -> None:
        assert decode_access_token("garbage.token.value") is None

    def test_tampered_token_returns_none(self) -> None:
        token = create_access_token(user_id=1)
        tampered = token[:-4] + "XXXX"
        assert decode_access_token(tampered) is None
