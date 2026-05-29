import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    PROJECT_NAME = "DATABASE"
    PROJECT_VERSION = "1.0.0"
    POSTGRES_USER = os.getenv("DB_USER")
    POSTGRES_PASSWORD = os.getenv("DB_PASSWORD")
    POSTGRES_SERVER = os.getenv("DB_SERVER")
    POSTGRES_PORT = os.getenv("DB_PORT")
    POSTGRES_DB = os.getenv("DB_NAME")
    
    @property
    def DATABASE_URL(self):
        return f"postgresql://{self.POSTGRES_USER}:{self.POSTGRES_PASSWORD}@{self.POSTGRES_SERVER}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"

# Create instance
config = Config()
print("Database URL:", config.DATABASE_URL)  # For debugging purposes