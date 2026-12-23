from decimal import Decimal
from sqlalchemy import Engine
from db import engine
from repositories.invoice_repository import InvoiceRepository, invoice_repository
from repositories.product_repository import ProductRepository, product_repository
from repositories.user_repository import UserRepository, user_repository
from repositories.product_invoice_repository import (
    ProductInvoiceRepository,
    product_invoice_repository,
)
from utils.products import validate_stock_and_calculate_total
from models.sell_item import SellItem
from models.product import Product
from typing import Any
from models.invoices import Invoice
from models.product_invoice import ProductInvoice
from models.invoice_with_products import InvoiceWithProducts

class InvoiceService:
    def __init__(
        self,
        engine: Engine,
        invoice_repo: InvoiceRepository,
        product_repo: ProductRepository,
        user_repo: UserRepository,
        product_invoice_repo: ProductInvoiceRepository,
    ):
        self.engine = engine
        self.invoice_repo = invoice_repo
        self.product_repo = product_repo
        self.user_repo = user_repo
        self.product_invoice_repo = product_invoice_repo
        
    
    def get_invoice_info(self, filters: dict[str, Any] | None = None) -> list[dict]:
        with self.engine.begin() as conn:
            print("Get invoice info by filters")
            invoices: list[Invoice] = self.invoice_repo.get_invoice_info(conn, filters)
            print("Get products by invoices")
            invoice_with_products: list[InvoiceWithProducts] = self.product_invoice_repo.get_products_invoice_by_invoice_id(conn, invoices)
            
        return invoice_with_products

    def create_invoice(self, user_id: int, items: list[SellItem]) -> dict:
        product_ids: list[int] = [item.id for item in items]

        with self.engine.begin() as conn:
            print("User id validation")
            if not self.user_repo.get_by_id(user_id, conn):
                raise ValueError("User id not found")

            print("Fetch products info")
            products: dict[int, Product] = self.product_repo.get_products_for_update(
                product_ids, conn
            )

            print("Check product stock")
            subtotal_by_id: dict[int, Decimal]
            total: Decimal
            subtotal_by_id, total = validate_stock_and_calculate_total(products, items)
            
            print("Add invoice in db")
            print(f"user id is {user_id}")
            invoice_id: int = self.invoice_repo.create_invoice(conn, user_id, total)

            print("Add product relation with invoice")
            inserted_ids: list[int] = (
                self.product_invoice_repo.add_invoice_products_data(
                    conn, products, invoice_id, items, subtotal_by_id
                )
            )
            
            print("Reduce stock from products")
            product_repository.reduce_stock_products(conn, items)
             
            return invoice_id

        return {
            "invoice_id": invoice_id,
            "total": total,
            "invoice_product_ids": inserted_ids,
        }

invoice_service = InvoiceService(
    engine=engine,
    invoice_repo=invoice_repository,
    product_repo=product_repository,
    user_repo=user_repository,
    product_invoice_repo=product_invoice_repository,
)
