"""Authentication endpoints: signup, signin, signout."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.database import get_db
from app.models import User
from app.schemas import AuthResponse, SignInRequest, SignUpRequest
from app.security import create_access_token, hash_password, verify_password

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/signup", response_model=AuthResponse, status_code=status.HTTP_201_CREATED)
def signup(body: SignUpRequest, db: Session = Depends(get_db)) -> AuthResponse:
    """Register a new user account and return an access token."""
    existing = db.query(User).filter(User.email == body.email).first()
    if existing is not None:
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail="Email already registered",
        )

    user = User(email=body.email, password_hash=hash_password(body.password))
    db.add(user)
    db.commit()
    db.refresh(user)

    token = create_access_token(user.id)
    return AuthResponse(token=token)


@router.post("/signin", response_model=AuthResponse)
def signin(body: SignInRequest, db: Session = Depends(get_db)) -> AuthResponse:
    """Authenticate a user and return an access token."""
    user = db.query(User).filter(User.email == body.email).first()
    if user is None or not verify_password(body.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    token = create_access_token(user.id)
    return AuthResponse(token=token)


@router.post("/signout", status_code=status.HTTP_200_OK)
def signout() -> dict:
    """Sign out the current user.

    With stateless JWT auth, the client discards the token.
    This endpoint exists for API completeness.
    """
    return {"detail": "Successfully signed out"}
