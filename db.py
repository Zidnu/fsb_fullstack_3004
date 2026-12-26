
import os

from dotenv import load_dotenv
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker


def a_plus_b(a, b):
    return a + b

a_plus_b(5, 5)
a_plus_b(2, 2)
a_plus_b(4, 1)

load_dotenv()

# postgresql+psycopg2://postgres:salasana@localhost:5433/lainaamo
DATABASE_URL = os.getenv('DATABASE_URL', "")

# engine luodaan kerran koko sovelluksen eliniäksi
engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Kaikki model-luokat perivät tämän
Base = declarative_base()


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()