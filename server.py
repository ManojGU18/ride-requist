from fastapi import FastAPI
from pydantic import BaseModel
import psycopg2

app = FastAPI()

# Data model for ride request
class RideRequest(BaseModel):
    source_location: str
    dest_location: str
    user_id: int

# Connect to PostgreSQL
try:
    conn = psycopg2.connect(
        dbname="rides_db",          # your database
        user="postgres",            # your Postgres username
        password="Manoj2005",   # your Postgres password
        host="127.0.0.1",
        port="5432"
    )
    cursor = conn.cursor()
    postgres_connected = True
    print("✅ Connected to PostgreSQL successfully!")
except Exception as e:
    print("❌ Could not connect to PostgreSQL. Using print-only mode.")
    print(e)
    postgres_connected = False

# API endpoint to create ride
@app.post("/ride/request")
def create_ride(request: RideRequest):
    if postgres_connected:
        cursor.execute(
            "INSERT INTO rides (user_id, source_location, dest_location) VALUES (%s, %s, %s)",
            (request.user_id, request.source_location, request.dest_location)
        )
        conn.commit()
        return {"message": "Ride saved to PostgreSQL!", "data": request.dict()}
    else:
        print("We will store this data in Postgres now:", request.dict())
        return {"message": "Received ride request (print-only)", "data": request.dict()}
