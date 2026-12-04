from db import PgManager
from datetime import date
from helpers.validations import *
from helpers.sql_loader import load_sql
from db import PgManager
from models.user import User
from helpers.sql_query_creator import build_filtered_query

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
            "user_status_id": user_record[8]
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
        
        query = load_sql("get_user_status_by_description.sql")
        params = ('current', )
        result = self.db_manager.execute_query(query, params)
        current_id = result[0]
            
        # Creating car
        query = load_sql("create_user.sql")
        params = (
            user.name, user.last_name, user.email, user.username, 
            user.password, user.birthdate, user.active_account, current_id
        )
        created = self.db_manager.execute_query(query, params)
        
        return created[0][0] if created else None

    def get_list(self, request_arg: dict[str, str] | None = None):
        base_query = load_sql("get_all_users.sql")
        
        ALLOWED_FILTERS = {
            "id": "id",
            "username": "username",
            "email": "email",
            "name": "name",
            "last_name": "last_name",
            "birthdate": "birthdate",
            "user_status_id": "user_status_id",
            "active_account": "active_account",
        }
        
        query, params = build_filtered_query(
            base_query=base_query,
            filters=request_arg,
            allowed_filters=ALLOWED_FILTERS,
            placeholder="%s",  
            order_by="ORDER BY id DESC"
        )

        results = self.db_manager.execute_query(query, params)
        return [self._format_user(result) for result in results] 