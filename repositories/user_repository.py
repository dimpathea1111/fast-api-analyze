
from config.session import Session
from model.users import User
from pydantic import EmailStr
from sqlalchemy import select


def get_user_by_email(db: Session, email:EmailStr)-> User:
    return db.scalar(select(User).where(User.email == email))

# get user by id 
def get_user_by_id(db: Session, user_id: int) -> User | None:
    return db.get(User, user_id)

# # app/repositories/user_repository.py
# from sqlalchemy import select
# from sqlalchemy.orm import Session

# from app.models.user import User


# def get_by_email(db: Session, email: str) -> User | None:
#     return db.scalar(select(User).where(User.email == email))


# def get_by_id(db: Session, user_id: int) -> User | None:
#     return db.get(User, user_id)