from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.engine import URL
from config import settings


# url = URL.create(
#     drivername="postgresql",
#     username="postgres",
#     password="",
#     host="localhost",
#     database="mydb", 
#     port=5432
# )

engine = create_engine(
    settings.DATABASE_URL, 
    pool_timeout=30, 
    pool_pre_ping=True
)
Session = sessionmaker(bind=engine)
db = Session()