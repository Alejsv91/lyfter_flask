from decimal import Decimal
from sqlalchemy import Engine, Connection, insert, select
from db import engine, product_invoice_table
from models.product import Product
from models.sell_item import SellItem
from models.invoices import Invoice
from models.product_invoice import ProductInvoice
from models.invoice_with_products import InvoiceWithProducts

ALLOWED_FILTERS = {
    "invoice_id": product_invoice_table.c.invoice_id
}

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
    
    def get_products_invoice_by_invoice_id(self, conn: Connection, invoices: list[Invoice]):
        invoice_ids: list[int] = [ invoice.id for invoice in invoices]
        
        stmt = select(product_invoice_table).where(product_invoice_table.c.invoice_id.in_(invoice_ids))
        rows = conn.execute(stmt).mappings().all()
        
        products_by_invoice: dict[int, list[ProductInvoice]] = {}
        
        for row in rows:
            item = ProductInvoice(
                id=row["id"],
                product_id=row["product_id"],
                invoice_id=row["invoice_id"],
                quantity=row["quantity"],
                price=row["price"],
                subtotal=row["subtotal"]
            )
            
            products_by_invoice.setdefault(item.invoice_id, []).append(item)
            
        return [
            InvoiceWithProducts(
                invoice=invoice,
                products_in_invoice=products_by_invoice.get(invoice.id, [])
            )
            for invoice in invoices
        ]

product_invoice_repository = ProductInvoiceRepository(engine)
