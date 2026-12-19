from db import Engine
from repositories.invoice_repository import InvoiceRepository
from repositories.product_repository import ProductRepository
from models.sell_item import SellItem

class Invoiceservice:
    def __init__(self, engine: Engine, invoice_repo: InvoiceRepository, product_repo: ProductRepository):
        self.engine = engine
        self.invoice_repo = invoice_repo
        self.product_repo = product_repo
    
    def create_invoice(self, user_id: int, items: list[SellItem]) -> dict:
        product_ids = [item.id for item in items]
        
        with self.engine.begin() as conn:
            products = self.product_repo.get_products_for_update(product_ids, conn)
            print("Add invoice in db")
            
        
        print("Add info in product_invoice db")
        print("Update stock in Product db")