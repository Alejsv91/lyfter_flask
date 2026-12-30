from decimal import Decimal
import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker
from sqlalchemy.schema import CreateSchema
from db.models import Base, Fruit, Role, User

env_path = Path(__file__).resolve().parent.parent / "local.env"
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")
DB_SCHEMA = os.getenv("DB_SCHEMA", "flask_tarea_5")

if not all([DB_USER, DB_PASSWORD, DB_NAME]):
    raise ValueError(f"Faltan DB_USER, DB_PASSWORD o DB_NAME en {env_path}")

DB_URI = f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(
    DB_URI,
    echo=True,
    connect_args={"options": f"-c search_path={DB_SCHEMA}"},
)

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)

DEFAULT_FRUITS = [
    {"name": "Manzana", "stock": 50, "price": Decimal("12.50")},
    {"name": "Banano", "stock": 80, "price": Decimal("20.00")},
    {"name": "Fresa", "stock": 30, "price": Decimal("5.25")},
]

DEFAULT_ROLES = [
    {"description": "admin"},
    {"description": "customer"}
]

DEFAULT_USERS = [
    {"email":"ale@hotmail.com", "password":"Exasdfawef32165fas", "role_id":1},
    {"email":"enzo@hotmail.com", "password":"AaewfAfeDflj3asdf1", "role_id":2}
]

from decimal import Decimal
from sqlalchemy import select

DEFAULT_FRUITS = [
    {"name": "Manzana", "stock": 50, "price": Decimal("12.50")},
    {"name": "Banano", "stock": 80, "price": Decimal("20.00")},
    {"name": "Fresa", "stock": 30, "price": Decimal("5.25")},
]

DEFAULT_ROLES = [
    {"description": "admin"},
    {"description": "customer"},
]

DEFAULT_USERS = [
    {"email": "ale@hotmail.com", "password": "Exasdfawef32165fas", "role": "admin"},
    {"email": "enzo@hotmail.com", "password": "AaewfAfeDflj3asdf1", "role": "customer"},
]


def seed_default_values() -> None:
    with SessionLocal() as session:
        with session.begin():
            existing_names = set(session.scalars(select(Fruit.name)).all())
            missing_fruits = [
                Fruit(**item)
                for item in DEFAULT_FRUITS
                if item["name"] not in existing_names
            ]
            if missing_fruits:
                session.add_all(missing_fruits)

            existing_roles = set(session.scalars(select(Role.description)).all())
            missing_roles = [
                Role(**role)
                for role in DEFAULT_ROLES
                if role["description"] not in existing_roles
            ]
            if missing_roles:
                session.add_all(missing_roles)
                session.flush()

            role_ids_by_description = dict(
                session.execute(select(Role.description, Role.id)).all()
            )

            existing_users = set(session.scalars(select(User.email)).all())
            missing_users = [
                User(
                    email=user["email"],
                    password=user["password"],
                    role_id=role_ids_by_description[user["role"]],
                )
                for user in DEFAULT_USERS
                if user["email"] not in existing_users
            ]
            if missing_users:
                session.add_all(missing_users)

                
            
# Agregar las keys
# resolver problemas de app
# crear el repo de user


def init_db() -> None:
    with engine.begin() as conn:
        conn.execute(CreateSchema(DB_SCHEMA, if_not_exists=True))
    Base.metadata.create_all(bind=engine)
    seed_default_values()


if __name__ == "__main__":
    init_db()
    print(
        f"Tablas verificadas/creadas en '{DB_SCHEMA}':",
        list(Base.metadata.tables.keys()),
    )
