from sqlalchemy import create_engine
from sqlalchemy import MetaData
from sqlalchemy import Table, Column, Integer, String
from dotenv import load_dotenv
import os
from pathlib import Path


env_path = Path(__file__).resolve().parent.parent / "local.env"
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
# DB_HOST = os.getenv("DB_HOST", "localhost")
# DB_PORT = os.getenv("DB_PORT", "5432")
# DB_NAME = os.getenv("DB_NAME")
# DB_SCHEMA = os.getenv("DB_SCHEMA", "lyfter_tarea_tres")
print(f"This is the user: {DB_USER} and the password: {DB_PASSWORD}")

DB_URI = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@localhost:5432/postgres"
engine = create_engine(DB_URI)

metadata_obj = MetaData()

user_table = Table(
    "users",
    metadata_obj,
    Column("id", Integer, primary_key=True),
    Column("username", String(30), unique=True, nullable=False),
    Column("password", String, nullable=False),
)

metadata_obj.create_all(engine)