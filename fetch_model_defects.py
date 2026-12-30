import csv

import requests
from time import perf_counter

with open("data/yaris_cars.csv", "r", newline="", encoding="utf-8") as file:
    plates = [row["kenteken"] for row in csv.DictReader(file)]

url = "https://opendata.rdw.nl/resource/a34c-vvps.json"

defects = []
timerStart = perf_counter()

for start in range(0,800,300):
    quotedBatch = ",".join(f"'{plate}'" for plate in plates[start:start+300])    
    params = {
        "$select": "kenteken, meld_datum_door_keuringsinstantie, gebrek_identificatie, aantal_gebreken_geconstateerd",
        "$where": f"kenteken in({quotedBatch})",
        "$limit": 300000,
    }
    response = requests.get(url, params=params, timeout=30)
    response.raise_for_status()
    batch_defects = response.json()
    print(len(batch_defects))
    defects.extend(batch_defects)

timerEnd = perf_counter()
print(timerEnd - timerStart)

print(len(defects))