from sqlalchemy import insert, select

from db import engine, user_table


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

    def get_by_id(self, user_id):
        stmt = select(user_table).where(user_table.c.id == user_id)
        with self.engine.connect() as conn:
            result = conn.execute(stmt)
            return result.first()


user_repository = UserRepository(engine)