"""Pydantic schemas for request validation and response serialization."""

from datetime import datetime

from pydantic import BaseModel, EmailStr, Field

MIN_PASSWORD_LENGTH = 8


class SignUpRequest(BaseModel):
    """Payload for creating a new account."""

    email: EmailStr
    password: str = Field(min_length=MIN_PASSWORD_LENGTH)


class SignInRequest(BaseModel):
    """Payload for authenticating an existing account."""

    email: EmailStr
    password: str


class AuthResponse(BaseModel):
    """Response returned after successful signup or signin."""

    token: str
    token_type: str = "bearer"


class UserProfile(BaseModel):
    """Public-facing user profile returned by GET /api/me."""

    id: int
    email: str
    created_at: datetime

    model_config = {"from_attributes": True}


class ErrorResponse(BaseModel):
    """Standard error envelope."""

    detail: str
