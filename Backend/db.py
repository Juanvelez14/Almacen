"""
Conexión a SQL Server usando SQLAlchemy + pyodbc.
Lee los datos desde el archivo .env ubicado en la raíz del proyecto.
"""

import os
import urllib
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from dotenv import load_dotenv

# Cargar variables del archivo .env que está en la raíz
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ENV_PATH = os.path.join(BASE_DIR, ".env")
load_dotenv(ENV_PATH)

# Leer variables del entorno
server = os.getenv("DB_SERVER", "localhost")
database = os.getenv("DB_NAME", "ALMACEN")
driver = os.getenv("DB_DRIVER", "ODBC Driver 18 for SQL Server")
trusted = os.getenv("DB_TRUSTED", "yes")
user = os.getenv("DB_USER")
password = os.getenv("DB_PASSWORD")

# Construir cadena de conexión dinámica
if trusted.lower() == "yes":
    conn_str = f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};Trusted_Connection=yes;Encrypt=no;"
else:
    conn_str = f"DRIVER={{{driver}}};SERVER={server};DATABASE={database};UID={user};PWD={password};Encrypt=no;"

# Codificar y crear el engine de SQLAlchemy
params = urllib.parse.quote_plus(conn_str)
engine = create_engine(f"mssql+pyodbc:///?odbc_connect={params}", pool_pre_ping=True, future=True)

# Configurar sesión
SessionLocal = sessionmaker(bind=engine, autocommit=False, autoflush=False, future=True)

# Función para obtener sesión (útil en FastAPI o scripts)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
