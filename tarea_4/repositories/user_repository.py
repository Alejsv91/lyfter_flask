from sqlalchemy import insert, select, Connection
from db import engine, user_table, role_table


class UserRepository:
    def __init__(self, engine):
        self.engine = engine

    def create(self, email:str, password_hash: str, role_id:int):
        stmt = (
            insert(user_table)
            .values(email=email, password_hash=password_hash, role_id=role_id)
            .returning(user_table.c.id)
        )
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            conn.commit()
        return result.first()

    def get_by_credentials(self, email, password_hash):
        stmt = select(user_table).where(
            user_table.c.email == email,
            user_table.c.password_hash == password_hash,
        )
        
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()

    def get_by_id(self, user_id: int, conn: Connection | None = None):
        stmt = select(user_table).where(user_table.c.id == user_id)
        
        if conn is not None:
            return conn.execute(stmt).first()
        
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()
        
    def get_with_role(self, user_id):
        stmt = (
            select(
                user_table.c.id,
                user_table.c.email,
                user_table.c.role_id,
                role_table.c.description.label("role_description")
            ).select_from(
                user_table.join(role_table, user_table.c.role_id == role_table.c.id)
            )
            .where(user_table.c.id == user_id)
        )
        with self.engine.connect() as conn:
            return conn.execute(stmt).first() 


user_repository = UserRepository(engine)