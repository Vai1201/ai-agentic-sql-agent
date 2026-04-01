from sqlalchemy import create_engine, inspect, text
import os
from dotenv import load_dotenv

# Load env variables
load_dotenv()

DB_HOST = os.getenv("PG_HOST")
DB_USER = os.getenv("PG_USER")
DB_PASSWORD = os.getenv("PG_PASSWORD")
DB_NAME = os.getenv("PG_DATABASE")
DB_PORT = os.getenv("PG_PORT")

DATABASE_URL = f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

engine = create_engine(DATABASE_URL)


# Test DB Connection (Print Version)
def test_connection():
    try:
        with engine.connect() as conn:
            print("✅ Database connected successfully")
    except Exception as e:
        print("❌ Connection failed:", str(e))


# Get DB Schema (Print Version)
def get_schema():
    query = """
    SELECT table_name, column_name, data_type
    FROM information_schema.columns
    where table_schema = :database;
    """

    with engine.connect() as conn:
        result = conn.execute(text(query), {"database": DB_NAME})
        schema_info = result.fetchall()

    schema_dict = {}
    for table_name, column_name, data_type in schema_info:
        if table_name not in schema_dict:
            schema_dict[table_name] = []
        schema_dict[table_name].append((column_name, data_type))
    return schema_dict  

# Run Connection Test
if __name__ == "__main__":
    test_connection()
