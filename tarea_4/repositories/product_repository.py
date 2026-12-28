from decimal import Decimal
from typing import Any
from sqlalchemy import Engine, insert, select, delete, Connection, update, bindparam
from sqlalchemy.exc import SQLAlchemyError
from db import product_table, engine
from utils.query_filters import add_filters
from utils.query_updater import build_update_stmt
from utils.validations import require_int, require_str, require_decimal
from models.product import Product
from models.sell_item import SellItem
from werkzeug.exceptions import NotFound

ALLOWED_FILTERS = {
    "id": product_table.c.id,
    "name": product_table.c.name,
    "price": product_table.c.price,
    "quantity": product_table.c.quantity,
}

ALLOWED_FIELDS = {
    "name": (product_table.c.name, require_str),
    "price": (product_table.c.price, require_decimal),
    "quantity": (product_table.c.quantity, require_int),
}

class ProductRepository:
    def __init__(self, engine: Engine):
        self.engine: Engine = engine

    def reduce_stock_products(self, conn: Connection, items: list[SellItem]) -> int:
        if not items:
            return 0

        rows = [
            {
                "b_product_id": item.id,
                "b_quantity": item.quantity,
            }
            for item in items
        ]

        stmt = (
            update(product_table)
            .where(
                product_table.c.id == bindparam("b_product_id"),
                product_table.c.quantity >= bindparam("b_quantity"),
            )
            .values(quantity=product_table.c.quantity - bindparam("b_quantity"))
        )

        result = conn.execute(stmt, rows)

        if result.rowcount != len(rows):
            raise ValueError("One or more products were not found or lack sufficient stock")

        return result.rowcount
    
    def get_product_by_id(self, product_id: int):
        product_id = require_int(product_id, "product_id")

        stmt = (
            select(
                product_table.c.id,
                product_table.c.name,
                product_table.c.price,
                product_table.c.quantity,
            )
            .where(product_table.c.id == product_id)
        )
        try:
            with self.engine.connect() as conn:
                row = conn.execute(stmt).mappings().one_or_none()
                return dict(row) if row is not None else None
        except SQLAlchemyError:
            raise
     
                
    def get_products_for_update(self, product_ids: list[int], conn: Connection) -> dict[int, Product]:
        if not product_ids:
            return {}
        
        stmt = (
            select(    
                product_table.c.id,
                product_table.c.name,
                product_table.c.price,
                product_table.c.quantity
            )
            .where(product_table.c.id.in_(sorted(product_ids)))
            .with_for_update()
        )
        
        rows = conn.execute(stmt).mappings().all()
        return {
            row["id"]: Product(
                id=row["id"],
                name=row["name"],
                price=row["price"],
                quantity=row["quantity"],
            )
            for row in rows
        }
        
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
            products = [dict(row) for row in result.mappings().all()]
            
        if not products:
            raise NotFound("Product not found with the selected filters")
        
        return products

    def update_product(self, product_id: int, json_body: dict[str, Any]) -> dict[str, Any]:
        require_int(product_id, "product_id")
        print("Adding fields to update")
        stmt = build_update_stmt(
            table=product_table,
            allowed_fields=ALLOWED_FIELDS,
            data=json_body,
            where_clause=(product_table.c.id == product_id),
        )
        print("Executing statement")
        try:
            with self.engine.begin() as conn:
                result = conn.execute(stmt)
                updated_row = result.mappings().first()

                if updated_row is None:
                    raise LookupError(f"Product with id {product_id} not found")

                return dict(updated_row)
        except SQLAlchemyError:
            raise
    
    def delete_product(self, product_id: int) -> bool:
        require_int(product_id,"product_id")
        
        stmt = (
            delete(product_table)
            .where(product_table.c.id == product_id)
            .returning(product_table.c.id)
        )
        
        try: 
            with self.engine.begin() as conn:
                result = conn.execute(stmt)
                deleted_id = result.scalar_one_or_none()
                
                if deleted_id is None:
                    raise LookupError(f"Product with id {product_id} not found")
            
            return True
        
        except SQLAlchemyError:
            raise

product_repository = ProductRepository(engine)
