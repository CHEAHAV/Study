import psycopg2
from psycopg2.extras import RealDictCursor

# --- CHANGE THESE TO YOUR ACTUAL POSTGRES CREDENTIALS ---
DB_CONFIG = {
    "dbname": "db_bot",
    "user": "postgres",
    "password": "123123",
    "host": "localhost",
    "port": "5432"
}

def get_connection():
    return psycopg2.connect(**DB_CONFIG) # type: ignore

def init_db():
    conn = get_connection()
    cur = conn.cursor()
    # Table to store customer data and their Telegram Chat ID
    cur.execute('''
        CREATE TABLE IF NOT EXISTS customers (
            id SERIAL PRIMARY KEY,
            name TEXT NOT NULL,
            phone TEXT UNIQUE NOT NULL,
            telegram_id TEXT UNIQUE,
            otp_code TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
    ''')
    conn.commit()
    cur.close()
    conn.close()