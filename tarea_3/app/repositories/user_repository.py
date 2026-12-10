from sqlalchemy.exc import SQLAlchemyError
from db.database import SessionLocal
from db.models import User
from sqlalchemy import select
from helpers.queries_helper import apply_filters, apply_update_fields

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
                raise
            
    def get_user_by_id(self, id: int) -> User:
        with SessionLocal() as session:
            stmt = select(User).where(User.id == int(id))
            user: User = session.scalar(stmt)
            
            if user is None:
                raise ValueError(f"User id:{id} not found")
            
            return user
                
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
            print(f"user_data {users_data[0]}")
            return users_data
        
    def update_user(self, user_id: int, json_body: dict[str, any]) -> dict [str, any] | None:
        if not isinstance(json_body, dict):
            raise ValueError("body should be an object")
        
        if not isinstance(user_id, int):
            raise ValueError("User id should be and int")
        
        ALLOWED_FIELDS = {
            "full_name": str
        }
        
        try:
            with SessionLocal() as session:
                user = session.get(User, user_id)
                if not user:
                    raise ValueError(f"User with id {id} is not registered in our database")
                
                apply_update_fields(ALLOWED_FIELDS, json_body, user)
                
                print('Commit changes')
                session.commit()
                print('refresh user')
                session.refresh(user)
                print("User updated")
                return self.to_dict(user)
            
        except Exception:
            session.rollback()
            raise
                        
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
                raise
                        
        