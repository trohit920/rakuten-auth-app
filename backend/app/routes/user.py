"""User profile endpoint."""

from fastapi import APIRouter, Depends

from app.dependencies import get_current_user
from app.models import User
from app.schemas import UserProfile

router = APIRouter(tags=["user"])


@router.get("/api/me", response_model=UserProfile)
def get_me(current_user: User = Depends(get_current_user)) -> UserProfile:
    """Return the profile of the currently authenticated user."""
    return UserProfile.model_validate(current_user)
