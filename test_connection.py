import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

print("Script started")
from sqlalchemy import text
from config import get_engine

with get_engine().connect() as conn:
    print("Connected to:", conn.execute(text("SELECT DATABASE()")).scalar())
    print("Tables:", conn.execute(text("SHOW TABLES")).fetchall())