import csv
from pathlib import Path

import requests

#---------- Variables to change for each brand/model: ----------
brand = "RENAULT"
model_names = ["CLIO", "CLIO E-TECH HYBRID", "CLIO (E-TECH HYBRID)"]
file_name = "data/clio_cars.csv"
#---------------------------------------------------------------

url = "https://opendata.rdw.nl/resource/m9d7-ebf2.json"
quoted_names = ",".join(f"'{name}'" for name in model_names)  
params = {
    "$select": "kenteken, datum_eerste_toelating, handelsbenaming",
    "$where": f"merk = '{brand}' and handelsbenaming in ({quoted_names})",
    "$limit": 1000000,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()
cars = response.json()

print(len(cars))

Path("data").mkdir(exist_ok=True)
with open(file_name, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["kenteken", "datum_eerste_toelating", "handelsbenaming"])
    writer.writeheader()
    writer.writerows(cars)