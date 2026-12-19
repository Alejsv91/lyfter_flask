from dataclasses import  dataclass
from utils.validations import require_int

@dataclass(frozen=True)
class SellItem:
    id:int
    quantity: int
    
    def __post_init__(self) -> None:
        require_int(self.id, "product_id")
        require_int(self.quantity, "quantity")
        
        if self.id <= 0:
            raise ValueError("Product id must be greater than 0")
        if self.quantity <= 0:
            raise ValueError("Product quantity must be greater than 0")
        
        