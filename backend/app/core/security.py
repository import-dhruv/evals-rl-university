"""Authentication: argon2id passwords and hashed bearer sessions."""
from __future__ import annotations

import hashlib
import secrets
from datetime import datetime, timedelta, timezone

from argon2 import PasswordHasher
from argon2.exceptions import VerifyMismatchError, VerificationError
from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.orm import Session

from ..config import settings
from ..db import get_db
from ..models import Session as SessionModel, User

ph = PasswordHasher(time_cost=2, memory_cost=64 * 1024, parallelism=2)
bearer = HTTPBearer(auto_error=False)


def hash_password(password: str) -> str:
    return ph.hash(password)


def verify_password(stored: str, password: str) -> bool:
    try:
        return ph.verify(stored, password)
    except (VerifyMismatchError, VerificationError):
        return False


def _hash_token(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def create_session(db: Session, user_id: str) -> str:
    token = secrets.token_urlsafe(32)
    db.add(
        SessionModel(
            user_id=user_id,
            token_hash=_hash_token(token),
            expires_at=datetime.now(timezone.utc) + timedelta(hours=settings.token_ttl_hours),
        )
    )
    db.commit()
    return token


def revoke_session(db: Session, token: str) -> None:
    row = db.query(SessionModel).filter(SessionModel.token_hash == _hash_token(token)).first()
    if row:
        row.revoked = True
        db.commit()


def _resolve_user(credentials, db) -> User | None:
    if credentials is None or not credentials.credentials:
        return None
    row = (
        db.query(SessionModel)
        .filter(SessionModel.token_hash == _hash_token(credentials.credentials), SessionModel.revoked.is_(False))
        .first()
    )
    if row is None or row.expires_at.replace(tzinfo=row.expires_at.tzinfo or timezone.utc) < datetime.now(timezone.utc):
        return None
    return db.get(User, row.user_id)


def current_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User:
    user = _resolve_user(credentials, db)
    if user is None:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Authentication required or token expired")
    return user


def optional_user(
    credentials: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db),
) -> User | None:
    return _resolve_user(credentials, db)
