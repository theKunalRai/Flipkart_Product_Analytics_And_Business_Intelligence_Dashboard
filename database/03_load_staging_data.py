
import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import URL, create_engine, text

# Project paths
ROOT_DIR = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT_DIR / "flipkart_other_products.csv"

# Load environment variables
load_dotenv(ROOT_DIR / ".env")

# Database configuration
db_url = URL.create(
    drivername="mysql+pymysql",
    username=os.getenv("DB_USER"),
    password=os.getenv("DB_PASSWORD"),
    host=os.getenv("DB_HOST"),
    port=int(os.getenv("DB_PORT")),
    database=os.getenv("DB_NAME")
)

engine = create_engine(db_url)

def load_other_products():
    # Read source CSV
    df = pd.read_csv(CSV_PATH)

    print(f"Source records: {len(df)}")

    # Basic validation before modifying staging table
    if df["product_id"].isnull().any():
        raise ValueError("CSV contains NULL product_id values")

    if df["product_id"].duplicated().any():
        raise ValueError("CSV contains duplicate product_id values")

    # Clear previous staging data for a full reload
    with engine.connect() as connection:
        connection.execute(
            text("TRUNCATE TABLE stg_flipkart_other_products")
        )
        connection.commit()

    # Insert records in batches
    df.to_sql(
        name="stg_flipkart_other_products",
        con=engine,
        if_exists="append",
        index=False,
        chunksize=1000,
        method="multi"
    )

    # Verify inserted records
    with engine.connect() as connection:
        count = connection.execute(
            text("SELECT COUNT(*) FROM stg_flipkart_other_products")
        ).scalar()

    print(f"Successfully loaded: {count} records")

    if count != len(df):
        raise ValueError("Source and database row counts do not match")

if __name__ == "__main__":
    try:
        load_other_products()
    finally:
        engine.dispose()
