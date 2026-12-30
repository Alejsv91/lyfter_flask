from typing import Any
from utils.validations import require_str, require_int, require_decimal
from db.database import SessionLocal
from db.models import Fruit
from sqlalchemy.exc import SQLAlchemyError

class FruitRepository:
    def to_dict(self, fruit: Fruit) -> dict:
        return {
            "id": fruit.id,
            "name": fruit.name,
            "stock": fruit.stock,
            "price": fruit.price
        }
    
    def create_fruit(self, json_body: dict[str, Any]) -> int:
        # get and validate values
        name = require_str(json_body.get("name"), "name")
        stock = require_int(json_body.get("stock"), "stock")
        price = require_decimal(json_body.get("price"), "price")
        
        # Create statement
        with SessionLocal() as session:
            try:
                new_fruit = Fruit(
                    name=name,
                    stock=stock,
                    price=price
                )
                session.add(new_fruit)
                session.commit()
                session.refresh(new_fruit)
                
                return self.to_dict(new_fruit)
            
            except SQLAlchemyError:
                session.rollback()
                raise
        
        