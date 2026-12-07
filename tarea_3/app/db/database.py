import os
from pathlib import Path
from dotenv import load_dotenv
from sqlalchemy import create_engine

# Busca 'local.env' en la carpeta padre de 'db/' (es decir, en 'app/local.env')
env_path = Path(__file__).resolve().parent.parent / "local.env"
load_dotenv(dotenv_path=env_path)

DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_HOST = os.getenv("DB_HOST", "localhost")
DB_PORT = os.getenv("DB_PORT", "5432")
DB_NAME = os.getenv("DB_NAME")
DB_SCHEMA = os.getenv("DB_SCHEMA", "lyfter_tarea_tres")

# Imprime esto temporalmente para verificar que leyó el archivo
print(f"Intentando conectar como: {DB_USER} a la BD: {DB_NAME}")

DB_URI = f"postgresql+psycopg://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"


engine = create_engine(DB_URI, echo=True)

try:
    connection = engine.connect()
    print("Connection successful!")
    connection.close()  # Cerramos la conexion cuando terminamos
except Exception as e:
    print("Connection failed:", e)