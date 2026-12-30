from typing import Any
from utils.validations import require_str, require_int, require_decimal
from db.database import SessionLocal
from db.models import Fruit
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy import select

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
    
    def get_fruit_by_id(self, fruit_id: int) -> dict[str, Any]:
        fruit_id = require_int(fruit_id, "fruit_id")
        with SessionLocal() as session:
            try:
                stmt = (
                    select(Fruit)
                    .where(Fruit.id == fruit_id)
                )
                
                fruit = session.scalars(stmt).one_or_none()
                return self.to_dict(fruit) if fruit else None
                
            except SQLAlchemyError:
                session.rollback()
                raise
        
        