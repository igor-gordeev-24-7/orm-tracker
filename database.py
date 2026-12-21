from sqlalchemy import create_engine, URL
from sqlalchemy.orm import sessionmaker

from config import DB_CONFIG

DB_URL = URL.create(**DB_CONFIG)

engine = create_engine(DB_URL, echo=True)

# Создаёт фабрику сессий SQLAlchemy, привязанную к движку engine.
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)