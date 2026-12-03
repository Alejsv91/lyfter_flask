from helpers.validations import validate_a_list_of_parameters, parse_valid_datetime
from datetime import datetime

class Rental:
    user_id: int
    car_id: int
    expected_rental_end_date: datetime
    
    
    def __init__(self, user_id: int, car_id: int, 
                 expected_rental_end_date: datetime):
        
        int_parameters = {
            "user_id": user_id,
            "car_id": car_id,
        }
        
        validate_a_list_of_parameters(int_parameters, int)
        
        self.user_id = user_id
        self.car_id = car_id
        self.expected_rental_end_date = parse_valid_datetime(expected_rental_end_date)