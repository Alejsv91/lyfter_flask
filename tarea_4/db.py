from sqlalchemy import (
    create_engine,
    MetaData,
    Table,
    Column,
    Integer,
    String,
    ForeignKey,
    Date,
    DateTime,
    DECIMAL,
    func,
)
from dotenv import load_dotenv
import os
from pathlib import Path

env_path = Path(__file__).resolve().parent.parent / "local.env"
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")

DB_URI = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@localhost:5432/postgres"
engine = create_engine(DB_URI)

metadata_obj = MetaData()

roles = Table(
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

invoices = Table(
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

products = Table(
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

product_invoice = Table(
    "product_invoice",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("product_id", Integer, ForeignKey("products.id"), nullable=False),
    Column("invoice_id", Integer, ForeignKey("invoices.id"), nullable=False),
    Column("quantity", Integer, nullable=False),
    Column("price", DECIMAL(10, 2), nullable=False),
    Column("subtotal", DECIMAL(10, 2), nullable=False),
)

metadata_obj.create_all(engine)
