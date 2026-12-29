# app/core/security.py
from datetime import datetime, timedelta, timezone
import jwt
from pwdlib import PasswordHash

from config.config import settings


password_hash = PasswordHash.recommended()


def hash_password(password: str) -> str:
    return password_hash.hash(password)


def verify_password(password: str, hashed_password: str) -> bool:
    return password_hash.verify(password, hashed_password)


def create_access_token(user_id: int) -> str:
    now = datetime.now(timezone.utc)
    expires = now + timedelta(minutes=settings.ACCESS_TOKEN_EXPIRE_MINUTES)
    claims = {"sub": str(user_id), "iat": now, "exp": expires}
    return jwt.encode(
        claims,
        settings.SECRET_KEY.get_secret_value(),
        algorithm="HS256",
    )