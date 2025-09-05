# client.py
import requests

url = "http://127.0.0.1:8000/ride/request"

ride_data = {
    "source_location": "Bangalore",
    "dest_location": "Mysore",
    "user_id": 101
}

response = requests.post(url, json=ride_data)

print("Server Response:", response.json())
