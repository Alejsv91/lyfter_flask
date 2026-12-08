import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

# Busca 'local.env' en la carpeta padre de 'db/' (es decir, en 'app/local.env')
env_path = Path(__file__).resolve().parent.parent / "local.env"
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")
DB_SCHEMA = os.getenv("DB_SCHEMA", "lyfter_tarea_tres")

DB_URI = f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

# Pasamos el search_path usando tu variable DB_SCHEMA
engine = create_engine(
    DB_URI,
    echo=True,
    connect_args={"options": f"-c search_path={DB_SCHEMA}"}
)

# Fábrica de sesiones para tus repositorios
SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
