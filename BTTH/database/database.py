from sqlalchemy.orm import Session,sessionmaker,declarative_base
from sqlalchemy import create_engine
DATABASE_URL = 'mysql+pymysql://root:25042006@localhost:3306/BTTH18'
engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(bind=engine)
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()