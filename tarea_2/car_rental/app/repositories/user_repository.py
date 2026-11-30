from db import PgManager
from datetime import date
from helpers.validations import *
from helpers.sql_loader import load_sql
from db import PgManager
from models.user import User

class UserRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        
    def _format_user(self, user_record):
        return {
            "id": user_record[0],
            "name": user_record[1],
            "last_name": user_record[2],
            "email": user_record[3],
            "username": user_record[4],
            "password": user_record[5],
            "birthdate": user_record[6],
            "active_account": user_record[7]
        }
        
    def create_user(self, user: User) -> int | None:
        query = load_sql("get_users_by_username_or_email.sql")
        params = (user.username, user.email)
        
        # execute_query devuelve algo como [(True, False)]
        result = self.db_manager.execute_query(query, params)
        username_exists, email_exists = result[0]
        
        if username_exists and email_exists:
            raise ValueError("Both username and email already exist")
        if username_exists:
            raise ValueError("Username already exists")
        if email_exists:
            raise ValueError("Email already exists")
            
        # Si ambos son False, continúa con la creación...
        query = load_sql("create_user.sql")
        params = (
            user.name, user.last_name, user.email, user.username, 
            user.password, user.birthdate, user.active_account
        )
        created = self.db_manager.execute_query(query, params)
        
        return created[0][0] if created else None

        
    def get_all(self):
        try:
            query = load_sql("get_all_users.sql")
            results = self.db_manager.execute_query(query)
            formatted_results = [self._format_user(result) for result in results]
            return formatted_results
        except Exception as error:
                print("Error getting all users from the database", error)
                return False