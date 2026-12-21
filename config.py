import os

from dotenv import load_dotenv

load_dotenv()

DB_CONFIG = {
    "host": os.getenv("DB_HOST"),
    "username": os.getenv("DB_USER"),
    "database": os.getenv("DB_NAME"),
    "password": os.getenv("DB_PASSWORD"),
    "port": os.getenv("DB_PORT"),
    "drivername": "postgresql+psycopg",
}