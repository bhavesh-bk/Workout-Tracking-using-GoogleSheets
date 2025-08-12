import requests
import os
from datetime import datetime


APP_ID = ""
API_KEY = ""

NUTRIENT_ENDPOINT = "https://trackapi.nutritionix.com/v2/natural/exercise"
SHEETY_ENDPOINT = "https://api.sheety.co/7180c7138bde4802a7c6eeb0b629248a/myWorkouts/workouts"

TOKEN = ""

params = {
    "query" : input("Tell me what you did : "),
    "gender" : "Male",
    "weight_kg" : 80,
    "height_cm" : 170,
    "age" : 22
    }
headers = {
    "x-app-id" : APP_ID,
    "x-app-key" : API_KEY
}

response = requests.post(url=NUTRIENT_ENDPOINT, json=params, headers=headers)
data = response.json()
# print(response.text)

today_date = datetime.now().strftime("%Y/%m/%d")
now_time = datetime.now().strftime("%X")

for exercise in data['exercises']:
    sheet_inputs = {
        "workout": {
            "date":today_date,
            "time":now_time,
            "exercise":exercise["name"].title(),
            "duration":exercise["duration_min"],
            "calories":exercise["nf_calories"]
        }
    }

bearer_header = {
    "Authorization" : f"Bearer {TOKEN}"
}

sheet_response = requests.post(url=SHEETY_ENDPOINT, json=sheet_inputs, headers=bearer_header)
# print(sheet_response.text)
