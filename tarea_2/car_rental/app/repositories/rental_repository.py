from db import PgManager
from helpers.sql_loader import load_sql
from helpers.validations import is_valid_int, is_valid_string
from models.rental import Rental

class RentalRepository:
    db_manager: PgManager
    
    def __init__(self, db_manager):
        self.db_manager = db_manager
        
    def _format_rental(self, rental_record):
        return {
            "id": rental_record[0],
            "user_id": rental_record[1],
            "car_id": rental_record[2],
            "rental_status_id": rental_record[3],
            "rental_start_date": rental_record[4],
            "expected_rental_end_date": rental_record[5],
            "rental_end_date": rental_record[6],
        }
        
    # def get_list(self, car_id: int | None):
    #     if not car_id == None:
    #         query = load_sql("get_rentals_by_car_id.sql")
    #         params = (car_id, )
    #         results = self.db_manager.execute_query(query, params)
    #     else:
    #         query = load_sql("get_all_rentals.sql")
    #         results = self.db_manager.execute_query(query)
 
    #     formatted_results = [self._format_rental(result) for result in results]
    #     return formatted_results
    
    #     ALLOWED_FILTERS = {
    #     "id",
    #     "user_id",
    #     "car_id",
    #     "rental_start_date",
    #     "expected_rental_end_date",
    #     "rental_end_date",
    #     "rental_status_id",
    # }

    # def get_list(self, filters: dict | None = None):
    #     base_query = load_sql("get_all_rentals.sql")
    #     conditions = []
    #     params = []

    #     if filters:
    #         for column, value in filters.items():
    #             if column in self.ALLOWED_FILTERS and value is not None:
    #                 conditions.append(f"{column} = %s")
    #                 params.append(value)

    #     if conditions:
    #         base_query += " WHERE " + " AND ".join(conditions)

    #     base_query += " ORDER BY id ASC;"

    #     results = self.db_manager.execute_query(base_query, tuple(params) if params else None)
    #     return [self._format_rental(result) for result in results]

        
        
        
    def get_rental_by_id(self, rental_id: int):
        if not is_valid_int(rental_id):
            raise ValueError("rental_id should be a valid int")
        
        query = load_sql("get_rental_by_id.sql")
        params = (rental_id,)
        result = self.db_manager.execute_query(query, params)
        
        if not result:
            raise ValueError("Current id are not registered in our database")
            
        return {
            "user_id": result[0][0],
            "car_id": result[0][1]
            }    
        
    def update_rental_status(self, rent_id: int, rent_status_id: int):
        print('Step 3')
        self.get_rental_by_id(rent_id)
        
        print('step 4')
        query = load_sql("update_rental_status.sql")
        params = (rent_status_id, rent_id)
        self.db_manager.execute_query(query, params)
        
        return True

    def complete_rental_by_id(self, rental_id: int, rental_status_id: int, car_status_id: int):
        print("step 1")
        rental_info = self.get_rental_by_id(rental_id)
        
        print("step 4 complete the rental")
        query = load_sql("update_complete_rental.sql")
        params = (rental_status_id, rental_id, car_status_id, rental_info["car_id"])
        self.db_manager.execute_query(query, params)
        
        return True
        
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
        params = (rental.user_id, rental.car_id, rental_active_status_id, 
                  rental.expected_rental_end_date, car_active_status_id)
        new_rental = self.db_manager.execute_query(query, params)
        
        return new_rental[0][0] if new_rental else None
        