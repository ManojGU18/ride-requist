import psycopg2

try:
    conn = psycopg2.connect(
        dbname="rides_db",         # Your database name
        user="postgres",           # Your PostgreSQL username
        password="Manoj2005",  # Replace with your PostgreSQL password
        host="127.0.0.1",          # Use 127.0.0.1 instead of localhost
        port="5432"
    )
    print("✅ Connected to PostgreSQL successfully!")
except Exception as e:
    print("❌ Connection failed:")
    print(e)
