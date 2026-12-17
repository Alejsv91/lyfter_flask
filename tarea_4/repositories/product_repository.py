from decimal import Decimal
from sqlalchemy import insert
from sqlalchemy.exc import SQLAlchemyError
from db import product_table, engine


class ProductRepository:
    def __init__(self, engine):
        self.engine = engine

    def create_product(self, name: str, price: Decimal, quantity: int):
        stmt = (
            insert(product_table)
            .values(name=name, price=price, quantity=quantity)
            .returning(product_table.c.id)
        )
        try:
            with self.engine.begin() as conn:   
                result = conn.execute(stmt)
                return result.scalar_one()
            
        except SQLAlchemyError as error:
            raise 

product_repository = ProductRepository(engine)
