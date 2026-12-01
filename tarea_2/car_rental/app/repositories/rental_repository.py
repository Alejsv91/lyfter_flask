from db import PgManager
from helpers.sql_loader import load_sql
from models.rental import Rental

class RentalRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        
    def create_new_rental(self, rental: Rental):
        print("step 1")
        query = load_sql("validate_rental_parameters.sql")
        params = (rental.user_id, rental.car_id, rental.rental_status_id)
        
        print("step 2")
        result = self.db_manager.execute_query(query, params)
        user_exists, car_exists, rental_status_id_exists = result[0]
        
        if not user_exists:
            raise ValueError("User id are not registered in our database")
        
        if not  car_exists:
            raise ValueError("Car id are not registered in our database")
        
        if not rental_status_id_exists:
            raise ValueError("Rental status id are not registered in our database")
        
        # Creating rental
        query = load_sql('create_rental.sql')
        new_rental = self.db_manager.execute_query(query, params)
        
        return new_rental[0][0] if new_rental else None
        