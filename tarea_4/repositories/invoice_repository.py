from sqlalchemy import Engine, Connection
from db import engine, invoice_table, product_invoice_table

class InvoiceRepository:
    def __init__(self, engine: Engine):
        self.engine: Engine = engine
    
    def create_invoice(conn: Connection):
        
        

invoice_repository = InvoiceRepository(engine)