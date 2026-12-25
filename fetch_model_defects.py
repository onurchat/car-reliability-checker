import csv

import requests

with open("data/yaris_cars.csv", "r", newline="", encoding="utf-8") as file:
    plates = [row["kenteken"] for row in csv.DictReader(file)]

quoted = ",".join(f"'{plate}'" for plate in plates[:5])

url = "https://opendata.rdw.nl/resource/a34c-vvps.json"
params = {
    "$select": "kenteken, meld_datum_door_keuringsinstantie, gebrek_identificatie, aantal_gebreken_geconstateerd",
    "$where": f"kenteken in({quoted})",
    "$limit": 300000,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

defects = response.json()

print(len(defects))

for defect in defects:
    print(defect["gebrek_identificatie"], defect["kenteken"])