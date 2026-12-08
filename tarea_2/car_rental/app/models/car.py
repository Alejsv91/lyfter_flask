from helpers.validations import is_valid_int
class Car:
    model_id: int
    car_status_id: int
        
    def __init__(self, model_id: int, car_status_id: int):
        int_parameters = {
            "model_id": model_id,
            "car_status_id": car_status_id
        }
        
        for field_name, value in int_parameters.items():
            if not is_valid_int(value):
                raise ValueError(f"Current parameter {field_name} must be an int")
        
        self.model_id = model_id
        self.car_status_id = car_status_id
        
        