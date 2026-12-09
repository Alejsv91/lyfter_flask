from sqlalchemy.exc import SQLAlchemyError
from db.database import SessionLocal
from db.models import User
from sqlalchemy import select
from helpers.queries_helper import apply_filters

class UserRepository:
    def to_dict(self, user) -> dict:
        return {
            "id": user.id,
            "full_name": user.full_name    
        }
        
    def create_user(self, full_name: str) -> User | None:
        with SessionLocal() as session:
            try:
                new_user = User(full_name = full_name)
                session.add(new_user)
                session.commit()
                session.refresh(new_user)
                return new_user
    
            except SQLAlchemyError as e:
                session.rollback()
                print(f"Error when try to create user: {e}")
                
    def get_all_users(self, filters: dict[str, str]) -> list[User]:
        ALLOWED_FILTERS = {
            "id": (User.id, int),
            "full_name": (User.full_name, str),
        }
        
        with SessionLocal() as session:
            if not filters:
                stmt = select(User).order_by(User.id)
            else:
                stmt = apply_filters(ALLOWED_FILTERS, filters, User)
                
            stmt.order_by(User.id)
            
            users =  list(session.scalars(stmt).all())
            users_data = [self.to_dict(user) for user in users]
            return users_data
        
    def update_user(self, user_id: int, new_full_name: str) -> User | None:
        with SessionLocal() as session:
            try:
                user = session.get(User, user_id)
                if not user:
                    print(f"User id: {user_id} not found")
                    return None
                
            except SQLAlchemyError as e:
                session.rollback()
                print(f"Error when try to update the user: {e}")
                return None
            
    def delete_user(self, user_id: int) -> bool:
        with SessionLocal() as session:
            try:
                user = session.get(User, user_id)
                if not user:
                    print(f"User id: {user_id} not found")
                    return False
                
                session.delete(user)
                session.commit()
                return True
            
            except SQLAlchemyError as e:
                session.rollback()
                print(f"Error when try to delete the user: {e}")
                return False
                        
        