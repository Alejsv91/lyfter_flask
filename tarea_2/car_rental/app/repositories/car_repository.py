from db import PgManager
from models.car import Car
from helpers.sql_loader import load_sql

class CarRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        
    def _format_car(self, car_records):
        pass
    
    def create_new_car(self, car: Car):
        query = load_sql('validate_car_parameters.sql')
        params = (car.model_id, car.car_status_id)
        
        result = self.db_manager.execute_query(query, params)
        model_exists, car_status_exists = result[0]
        
        if not model_exists and not car_status_exists:
            raise ValueError("Both model and car status are not registered in our database")
        
        if not model_exists:
            raise ValueError("Current model are not registered in our database")
        
        if not car_status_exists:
            raise ValueError("Current car status are not registered in our database")
        
        query = load_sql('create_car.sql')
        created_car_id = self.db_manager.execute_query(query, params)
        
        return created_car_id[0][0] if created_car_id else None