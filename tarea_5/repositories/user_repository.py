from utils.validations import require_str, require_int
from db.database import SessionLocal
from db.models import User
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select
from sqlalchemy.orm import selectinload

class UserRepository:
    def to_dict(self, user: User) -> dict:
        return {
            "id": user.id,
            "email": user.email,
            "password": user.password,
            "role_id": user.role_id,
            "role_description": user.role.description
        }
    
    def create(self, email: str, password: str, role_id:int):
        email = require_str(email.lower(), "email")
        password = require_str(password, "password")
        role_id = require_int(role_id, "role_id")
        
        with SessionLocal() as session:
            try:
                new_user = User(
                    email = email,
                    password = password,
                    role_id = role_id                    
                ) 
                session.add(new_user)
                session.commit()
                session.refresh(new_user)
                
                return self.to_dict(new_user)
            
            except SQLAlchemyError:
                session.rollback()
                raise

    def get_by_credentials(self, email: str, password: str):
        email = require_str(email, "email").lower()
        password = require_str(password, "password")

        with SessionLocal() as session:
            try:
                stmt = (
                    select(User)
                    .options(selectinload(User.role))
                    .where(User.email == email, User.password == password)
                )
                user = session.scalars(stmt).one_or_none()
                return self.to_dict(user) if user else None
            except SQLAlchemyError:
                session.rollback()
                raise
            
    def get_by_id(self, user_id):
        with SessionLocal() as session:
            try:
                stmt = (
                    select(User)
                    .where(User.id == user_id)
                )
                
                user = session.scalars(stmt).one_or_none()
                return self.to_dict(user) if user else None
            
            except SQLAlchemyError:
                session.rollback()
                raise
            
    def get_with_role(self, user_id):
        with SessionLocal() as session:
            try:
                stmt = (
                    select(User)
                    .where(User.id == user_id)
                )
                
                user = session.scalars(stmt).one_or_none()
                return self.to_dict(user) if user else None
            
            except SQLAlchemyError:
                session.rollback()
                raise
