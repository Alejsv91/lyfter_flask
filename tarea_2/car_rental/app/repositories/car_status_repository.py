from db import PgManager
from models.car_status import CarStatus
from helpers.validations import is_valid_string
from helpers.sql_loader import load_sql

class CarStatusRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager: PgManager):
        self.db_manager = db_manager
        
    def get_car_status_by_description(self, description: str) -> CarStatus:
        if not is_valid_string(description):
            raise ValueError("Description should be a valid string")

        query = load_sql("get_car_status_by_description.sql")
        params = (description.strip(),)
        result = self.db_manager.execute_query(query, params)

        if not result:
            raise ValueError(f"Rental status '{description}' is not registered in our database")

        row = result[0]
        return CarStatus(row[0], row[1])            
        