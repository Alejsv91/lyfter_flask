from decimal import Decimal
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import (
    Column,
    DECIMAL,
    Date,
    DateTime,
    Engine,
    ForeignKey,
    Integer,
    MetaData,
    String,
    Table,
    create_engine,
    func,
    select,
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

DEFAULT_USERS = [
    {
        "email": "ale@hotmail.com",
        "password_hash": "Abcd123Kljsfoif",
        "role": "admin",
    },
    {
        "email": "enzo@hotmail.com",
        "password_hash": "AZsdfoijgFFIJoij1234",
        "role": "customer",
    },
]

DEFAULT_PRODUCTS = [
    {
        "name": "papa",
        "price": Decimal("1500.00"),
        "quantity": 50,
    },
    {
        "name": "Culantro",
        "price": Decimal("400.25"),
        "quantity": 25,
    },
    {
        "name": "Masa",
        "price": Decimal("2000.00"),
        "quantity": 5,
    },
    {
        "name": "Pepino",
        "price": Decimal("600.00"),
        "quantity": 15,
    },
]


def init_db():
    print(f"Connecting to: {engine.url.render_as_string(hide_password=True)}")
    with engine.begin() as connection:
        connection.execute(CreateSchema(schema_name, if_not_exists=True))

    metadata_obj.create_all(engine)

    with engine.begin() as connection:
        # 1. Insert missing roles
        existing_roles = set(
            connection.scalars(
                select(role_table.c.description).where(
                    role_table.c.description.in_(DEFAULT_ROLES)
                )
            )
        )
        missing_roles = [
            {"description": role}
            for role in DEFAULT_ROLES
            if role not in existing_roles
        ]
        if missing_roles:
            result = connection.execute(
                insert(role_table)
                .values(missing_roles)
                .on_conflict_do_nothing(index_elements=["description"])
            )
            print("Inserted roles:", result.rowcount)

        # Fetch actual role IDs from DB instead of hardcoding 1 and 2
        role_rows = connection.execute(
            select(role_table.c.description, role_table.c.id).where(
                role_table.c.description.in_(DEFAULT_ROLES)
            )
        ).all()
        role_id_map = {desc: role_id for desc, role_id in role_rows}

        # 2. Insert missing users
        default_emails = [user["email"] for user in DEFAULT_USERS]
        existent_users = set(
            connection.scalars(
                select(user_table.c.email).where(
                    user_table.c.email.in_(default_emails)
                )
            )
        )

        missing_users = [
            {
                "email": user["email"],
                "password_hash": user["password_hash"],
                "role_id": role_id_map[user["role"]],
            }
            for user in DEFAULT_USERS
            if user["email"] not in existent_users
        ]

        if missing_users:
            result = connection.execute(
                insert(user_table)
                .values(missing_users)
                .on_conflict_do_nothing(index_elements=["email"])
            )
            print("Inserted users:", result.rowcount)

        # 3. Insert missing products
        default_product_names = [
            product["name"] for product in DEFAULT_PRODUCTS
        ]
        existent_products = set(
            connection.scalars(
                select(product_table.c.name).where(
                    product_table.c.name.in_(default_product_names)
                )
            )
        )

        missing_products = [
            product
            for product in DEFAULT_PRODUCTS
            if product["name"] not in existent_products
        ]

        if missing_products:
            result = connection.execute(
                insert(product_table)
                .values(missing_products)
                .on_conflict_do_nothing(index_elements=["name"])
            )
            print("Inserted products:", result.rowcount)


if __name__ == "__main__":
    init_db()
