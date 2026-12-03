from db import PgManager
from models.car import Car
from helpers.sql_loader import load_sql
from helpers.validations import is_valid_int, is_valid_string

class CarRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        
    def _format_car(self, car_record):
        return {
            "id": car_record[0],
            "car_status_id": car_record[1],
            "status_description": car_record[2],
            "model_id": car_record[3],
            "model_name": car_record[4]
        }
    
    def get_cars(self, model_id: int | None):
        if not model_id == None:
            if is_valid_int(model_id):
                query = load_sql("get_cars_by_model_id.sql")
                params = (model_id, )
                results = self.db_manager.execute_query(query, params)
            else:
                raise ValueError(f"Model id: '{model_id}' should be a valid int")    
        
        else:  
            query = load_sql("get_all_cars.sql")
            results = self.db_manager.execute_query(query)
        
        formatted_results = [self._format_car(result) for result in results]
        
        return formatted_results
        
    
    def update_car_status_by_id(self, car_id: int, status_id: int):
        # inputs validation
        if not is_valid_int(car_id):
            raise ValueError("The car id should be an int")
        
        if not is_valid_int(status_id):
            raise ValueError("The status should be an int")
        
        query = load_sql("validate_car_id_and_new_status_id.sql")
        params = (car_id, status_id)
        results = self.db_manager.execute_query(query, params)
        
        print("step 2")
        
        car_exists, status_exists_by_id = results[0]
        print(car_exists)
        
        if not car_exists:
            raise ValueError("Current car are not registered in our database")
        
        if not status_exists_by_id:
            raise ValueError("Current status are not registered in our database") 
        
        print("step 3")
        query = load_sql("update_car.sql")
        params = (status_id, car_id)
        results = self.db_manager.execute_query(query, params)
        id, car_status_id  = results[0]
        
        print("step 4")
        
        return id, car_status_id
    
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