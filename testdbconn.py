import psycopg2
from psycopg2 import sql, OperationalError

def connect_to_postgres():
    try:
        conn = psycopg2.connect(
            dbname="imr_data",
            user="admin",
            password="adminpass",
            host="localhost",  # Use "db" if running inside another Docker container
            port="5432"
        )
        print("✅ Connected to PostgreSQL successfully.")
        return conn
    except OperationalError as e:
        print(f"❌ Connection failed: {e}")
        return None

def test_query(conn):
    try:
        with conn.cursor() as cur:
            cur.execute("SELECT version();")
            version = cur.fetchone()
            print("📦 PostgreSQL version:", version[0])
    except Exception as e:
        print(f"❌ Query error: {e}")
    finally:
        conn.close()

if __name__ == "__main__":
    conn = connect_to_postgres()
    if conn:
        test_query(conn)