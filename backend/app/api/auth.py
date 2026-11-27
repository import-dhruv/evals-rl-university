"""Authentication endpoints."""
from __future__ import annotations

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from ..db import get_db
from ..models import User
from ..schemas import LoginRequest, RegisterRequest, TokenResponse
from ..core.security import create_session, current_user, hash_password, revoke_session, verify_password

router = APIRouter(prefix="/api/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse)
def register(req: RegisterRequest, db: Session = Depends(get_db)):
    if db.query(User).filter(User.email == str(req.email).lower()).first():
        raise HTTPException(status_code=409, detail="An account with that email already exists")
    user = User(
        email=str(req.email).lower(),
        display_name=req.display_name,
        password_hash=hash_password(req.password),
    )
    db.add(user)
    db.commit()
    token = create_session(db, user.id)
    return {"access_token": token, "user": {"id": user.id, "email": user.email, "display_name": user.display_name}}


@router.post("/login", response_model=TokenResponse)
def login(req: LoginRequest, db: Session = Depends(get_db)):
    user = db.query(User).filter(User.email == str(req.email).lower()).first()
    if user is None or not verify_password(user.password_hash, req.password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid email or password")
    token = create_session(db, user.id)
    return {"access_token": token, "user": {"id": user.id, "email": user.email, "display_name": user.display_name}}


@router.get("/me")
def me(user: User = Depends(current_user)):
    return {"id": user.id, "email": user.email, "display_name": user.display_name, "role": user.role}


@router.post("/logout")
def logout(token: str, user: User = Depends(current_user), db: Session = Depends(get_db)):
    revoke_session(db, token)
    return {"ok": True}
