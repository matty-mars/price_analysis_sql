import sqlite3
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve()

DB_PATH = PROJECT_DIR / "data" / "macroeconomics.db"
SCHEMA_PATH = PROJECT_DIR / "sql" / "schema.sql"

connection = sqlite3.connect(DB_PATH)

with open(SCHEMA_PATH, "r") as file:
    schema = file.read()

connection.executescript(schema)

connection.commit()
connection.close()