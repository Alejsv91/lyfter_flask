import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import (
    Column,
    DECIMAL,
    Date,
    DateTime,
    ForeignKey,
    Integer,
    MetaData,
    String,
    Table,
    create_engine,
    func,
    select,
    Engine
)
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.schema import CreateSchema

schema_name = "lyfter_flask_4"

env_path = Path(__file__).resolve().parent.parent / "local.env"
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

DB_URI = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@localhost:5432/postgres"
engine: Engine = create_engine(DB_URI)

metadata_obj = MetaData(schema=schema_name)

role_table = Table(
    "roles",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("description", String(50), unique=True, nullable=False),
)

user_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("email", String(100), unique=True, nullable=False),
    Column("password_hash", String, nullable=False),
    Column("role_id", Integer, ForeignKey("roles.id"), nullable=False),
)

invoice_table = Table(
    "invoices",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("user_id", Integer, ForeignKey("users.id"), nullable=False),
    Column(
        "created_at",
        DateTime,
        server_default=func.current_timestamp(),
        nullable=False,
    ),
    Column("total", DECIMAL(10, 2), nullable=False, server_default="0.00"),
)

product_table = Table(
    "products",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("name", String(100), unique=True, nullable=False),
    Column("price", DECIMAL(10, 2), nullable=False),
    Column(
        "income_date",
        Date,
        nullable=False,
        server_default=func.current_date(),
    ),
    Column("quantity", Integer, nullable=False),
)

product_invoice_table = Table(
    "product_invoice",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("product_id", Integer, ForeignKey("products.id"), nullable=False),
    Column("invoice_id", Integer, ForeignKey("invoices.id"), nullable=False),
    Column("quantity", Integer, nullable=False),
    Column("price", DECIMAL(10, 2), nullable=False),
    Column("subtotal", DECIMAL(10, 2), nullable=False),
)

DEFAULT_ROLES = ("admin", "customer")

def init_db():
    print(f"Conectando a: {engine.url.render_as_string(hide_password=True)}")
    with engine.begin() as connection:
        connection.execute(CreateSchema(schema_name, if_not_exists=True))

    metadata_obj.create_all(engine)

    with engine.begin() as connection:
        existing = set(
            connection.scalars(
                select(roles.c.description).where(
                    roles.c.description.in_(DEFAULT_ROLES)
                )
            )
        )
        print("Roles existentes:", existing)
        missing = [
            {"description": role}
            for role in DEFAULT_ROLES
            if role not in existing
        ]
        print("Roles por insertar:", missing)
        if missing:
            result = connection.execute(
                insert(roles)
                .values(missing)
                .on_conflict_do_nothing(index_elements=["description"])
            )
            print("Filas insertadas:", result.rowcount)



if __name__ == "__main__":
    init_db()
