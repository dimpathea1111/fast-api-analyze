# app/services/auth_service.py
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from config.security import hash_password, verify_password
from model.users import User
from repositories.user_repository import get_user_by_email
from schema.user import UserCreate
from config.exception.error import EmailAlreadyRegistered

def register_user(db: Session, data: UserCreate) -> User:
    email = str(data.email).strip().lower()
    user = User(
        name=data.name.strip(),
        email=email,
        hashed_password=hash_password(data.password),
    )
    db.add(user)
    try:
        db.commit()
    except IntegrityError as exc:  # Handles duplicate-email race conditions too.
        db.rollback()
        raise EmailAlreadyRegistered from exc
    db.refresh(user)
    return user


def authenticate_user(db: Session, email: str, password: str) -> User | None:
    user = get_user_by_email(db, email.strip().lower())
    if user is None or not user.is_active:
        return None
    if not verify_password(password, user.hashed_password):
        return None
    return user