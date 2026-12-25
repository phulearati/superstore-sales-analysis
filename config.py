import os
os.environ["DISABLE_SQLALCHEMY_CEXT_RUNTIME"] = "1"

from pathlib import Path
from urllib.parse import quote_plus
from dotenv import load_dotenv
from sqlalchemy import create_engine

load_dotenv(Path(__file__).parent / ".env")

def get_engine():
    user = os.getenv("DB_USER")
    pwd = os.getenv("DB_PASSWORD")
    host = os.getenv("DB_HOST")
    port = os.getenv("DB_PORT")
    db = os.getenv("DB_NAME")
    if not all([user, pwd, host, port, db]):
        raise SystemExit("ERROR: .env is empty or missing. Save the .env file (Ctrl+S) in the project folder.")
    return create_engine(f"mysql+pymysql://{user}:{quote_plus(pwd)}@{host}:{port}/{db}")