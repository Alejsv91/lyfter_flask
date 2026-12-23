from decimal import Decimal
from sqlalchemy import Engine, Connection, insert
from sqlalchemy.exc import SQLAlchemyError
from db import engine, invoice_table

class InvoiceRepository:
    def __init__(self, engine: Engine):
        self.engine: Engine = engine

    def create_invoice(self, conn: Connection, user_id: int, total: Decimal | float) -> int:
        if not isinstance(user_id, int):
            raise ValueError("user_id should be an integer")

        if not isinstance(total, (Decimal, float, int)):
            raise ValueError("Total should be a valid number")

        stmt = (
            insert(invoice_table)
            .values(user_id=user_id, total=total)
            .returning(invoice_table.c.id)
        )

        print("Creating invoice")
        try:
            result = conn.execute(stmt)
            # 1. Guardas el valor una sola vez en una variable
            invoice_id = result.scalar_one() 
            print(f"Invoice completed: {invoice_id}")
            
            # 2. Retornas la variable guardada
            return int(invoice_id)
        except SQLAlchemyError:
            raise

invoice_repository = InvoiceRepository(engine)
