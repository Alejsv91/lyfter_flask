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
            "active_account": user_record[7],
            "account_status_id": user_record[8]
        }
        
    def update_user_status(self, user_status: dict, user_id: int):
        # validate user status id
        print("Validate user status id")
        if not is_valid_bool(user_status["active_account"]):
            raise ValueError("user_status should be a bool")
        
        if not is_valid_int(user_status["user_status_id"]):
            raise ValueError("user_status_id should be  ann int")
        
        if not is_valid_int(user_id):
            raise ValueError("user_id should be and int")
        
        query = load_sql("validate_user_status_id_and_user_id.sql")
        params = (user_status["user_status_id"], user_id)
        
        result = self.db_manager.execute_query(query, params)
        user_status_exists, user_exists = result[0]
        
        if not user_status_exists:
            raise ValueError("Current user_status_id are not registered in our database")
        
        if not user_exists:
            raise ValueError("Current user_id are not registered in our database")
        
        #Update user status
        print(f"Updating user {user_id}")
        query = load_sql("update_user_status.sql")
        params = (
            user_status.get("active_account"),
            user_status.get("user_status_id"),
            user_id
        )
        result = self.db_manager.execute_query(query, params)

        if not result:
            return None

        return result[0][0]
        
    def create_user(self, user: User) -> int | None:
        query = load_sql("get_users_by_username_or_email.sql")
        params = (user.username, user.email)
        
        result = self.db_manager.execute_query(query, params)
        username_exists, email_exists = result[0]
        
        # username and email validation
        if username_exists and email_exists:
            raise ValueError("Both username and email already exist")
        if username_exists:
            raise ValueError("Username already exists")
        if email_exists:
            raise ValueError("Email already exists")
            
        # Creating car
        query = load_sql("create_user.sql")
        params = (
            user.name, user.last_name, user.email, user.username, 
            user.password, user.birthdate, user.active_account
        )
        created = self.db_manager.execute_query(query, params)
        
        return created[0][0] if created else None

        
    def get_all(self, username: str | None):
        try:
            if username == None:
                query = load_sql("get_all_users.sql")
                results = self.db_manager.execute_query(query)
            else: 
                query = load_sql("get_user_by_username.sql")
                params = (username, )
                results = self.db_manager.execute_query(query, params)
                
            formatted_results = [self._format_user(result) for result in results]
            return formatted_results
        except Exception as error:
                raise SystemError("Error getting all users from the database", error)