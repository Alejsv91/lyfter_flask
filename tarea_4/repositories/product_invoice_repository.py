from decimal import Decimal
from sqlalchemy import Engine, Connection, insert
from db import engine, product_invoice_table
from models.product import Product
from models.sell_item import SellItem


class ProductInvoiceRepository:
    
    def __init__(self, engine: Engine):
        self.engine: Engine = engine
        
    def add_invoice_products_data(
        self,
        conn: Connection,
        products: dict[int, Product],
        invoice_id: int,
        items: list[SellItem],
        subtotal_by_id: dict[int, Decimal],
    ) -> list[int]:
        print("Starting")
        if not products or not items:
            return []
        rows = [
            {
                "product_id": item.id,
                "invoice_id": invoice_id,
                "quantity": item.quantity,
                "price": products[item.id].price,
                "subtotal": subtotal_by_id.get(item.id),
            }
            for item in items
        ]
        
        stmt = insert(product_invoice_table).returning(product_invoice_table.c.id)
        result = conn.execute(stmt, rows)
        return list(result.scalars().all())


product_invoice_repository = ProductInvoiceRepository(engine)
