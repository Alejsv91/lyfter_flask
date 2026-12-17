from decimal import Decimal
from sqlalchemy import Engine, insert, select
from sqlalchemy.exc import SQLAlchemyError
from db import product_table, engine
from utils.query_filters import add_filters
from typing import Any

ALLOWED_FILTERS = {
    "id": product_table.c.id,
    "name": product_table.c.name,
    "price": product_table.c.price,
    "quantity": product_table.c.quantity
}

class ProductRepository:
    def __init__(self, engine: Engine):
        self.engine: Engine = engine

    def create_product(self, name: str, price: Decimal, quantity: int) -> int:
        stmt = (
            insert(product_table)
            .values(name=name, price=price, quantity=quantity)
            .returning(product_table.c.id)
        )
        try:
            with self.engine.begin() as conn:
                result = conn.execute(stmt)
                return result.scalar_one()
        except SQLAlchemyError:
            raise

    def get_products(self, filters: dict[str, Any] | None = None) -> list[dict]:
        stmt = select(product_table)
        stmt = add_filters(stmt, ALLOWED_FILTERS, filters)
        
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return [dict(row) for row in result.mappings().all()]


product_repository = ProductRepository(engine)
