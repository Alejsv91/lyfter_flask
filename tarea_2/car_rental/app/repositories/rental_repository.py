from db import PgManager
from helpers.sql_loader import load_sql
from models.rental import Rental

class RentalRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        
    def get_and_validate_status_by_description(self, description: str):
        query = load_sql("get_active_status_for_rental_and_car.sql")
        params = (description, description)

        result = self.db_manager.execute_query(query, params)

        if not result:
            raise ValueError(f"No results returned when searching for status '{description}'")

        car_active_status_id, rental_active_status_id = result[0]

        if not car_active_status_id:
            raise ValueError(f"The database does not contain status '{description}' in the table car_statuses")

        if not rental_active_status_id:
            raise ValueError(f"The database does not contain status '{description}' in the table rental_statuses")

        return car_active_status_id, rental_active_status_id
    
    def validate_rental_parameters(self, rental: Rental, rental_active_status_id: int):
        query = load_sql("validate_rental_parameters.sql")
        params = (rental.user_id, rental.car_id, rental.car_id, rental_active_status_id)
        results = self.db_manager.execute_query(query, params)
        user_exists, car_exists, car_has_active_rental = results[0]
        
        if not user_exists:
            raise ValueError("User id are not registered in our database")
        
        if not  car_exists:
            raise ValueError("Car id are not registered in our database")
        
        if car_has_active_rental:
            raise ValueError("Current car have an active rental!")
        
    def create_new_rental(self, rental: Rental):
        print('step 1')
        car_active_status_id, rental_active_status_id = (self.get_and_validate_status_by_description('active'))
        
        print('step 2')
        self.validate_rental_parameters(rental, rental_active_status_id)
        
        # Creating rental
        print('step 3')
        query = load_sql('create_rental.sql')
        params = (rental.user_id, rental.car_id, rental.rental_status_id, 
                  car_active_status_id)
        new_rental = self.db_manager.execute_query(query, params)
        
        return new_rental[0][0] if new_rental else None
        