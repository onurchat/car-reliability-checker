import csv
from pathlib import Path

import requests

url = "https://opendata.rdw.nl/resource/m9d7-ebf2.json"
params = {
    "$select": "kenteken, datum_eerste_toelating, handelsbenaming",
    "$where": "merk = 'TOYOTA' and handelsbenaming in ('YARIS', 'TOYOTA YARIS', 'TOYOTA YARIS HYBRID')",
    "$limit": 300000,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
cars = response.json()

print(len(cars))

Path("data").mkdir(exist_ok=True)
with open("data/yaris_cars.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["kenteken", "datum_eerste_toelating", "handelsbenaming"])
    writer.writeheader()
    writer.writerows(cars)