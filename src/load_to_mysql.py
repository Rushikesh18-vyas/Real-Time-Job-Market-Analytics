//////import pandas as pd
from sqlalchemy import create_engine, text
from urllib.parse import quote_plus
import os
from dotenv import load_dotenv

# Load environment variables from .env file
load_dotenv()

# Read the cleaned CSV file
df = pd.read_csv("data/processed/jobs_cleaned.csv")

# MySQL connection details from .env
username = os.getenv("MYSQL_USERNAME")
password = os.getenv("MYSQL_PASSWORD")
host = os.getenv("MYSQL_HOST")
port = os.getenv("MYSQL_PORT")
database = os.getenv("MYSQL_DATABASE")

# Encode special characters in password
password_encoded = quote_plus(password)

# Create connection to MySQL
engine = create_engine(
    f"mysql+pymysql://{username}:{password_encoded}@{host}:{port}/{database}"
)

# Load data into the jobs table


with engine.connect() as connection:
    connection.execute(text("DELETE FROM jobs"))
    connection.commit()

df.to_sql(
    name="jobs",
    con=engine,
    if_exists="append",
    index=False
)

print("Data loaded successfully into MySQL!")
print("Total rows loaded:", len(df))