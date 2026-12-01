from helpers.validations import validate_a_list_of_parameters

class Rental:
    user_id: int
    car_id: int
    rental_status_id: int
    
    def __init__(self, user_id: int, car_id: int, rental_status_id: int):
        int_parameters = {
            "user_id": user_id,
            "car_id": car_id,
            "rental_status_id": rental_status_id
        }
        
        validate_a_list_of_parameters(int_parameters, int)
        
        self.user_id = user_id
        self.car_id = car_id
        self.rental_status_id = rental_status_id