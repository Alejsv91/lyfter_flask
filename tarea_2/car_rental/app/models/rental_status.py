from helpers.validations import is_valid_int, is_valid_string

class RentalStatus:
    id: int
    description: str
    
    def __init__(self, id: int, description: str):
        if not is_valid_int(id):
            raise ValueError("id should be a int")
        
        if not is_valid_string(description):
            raise ValueError("Description should bea valid str")
        
        self.id = id
        self.description = description
        