import csv

import requests
from time import perf_counter

#---------- Variables to change for each brand/model: ----------
model = "clio"
#---------------------------------------------------------------

with open(f"data/{model}_cars.csv", "r", newline="", encoding="utf-8") as file:
    plates = [row["kenteken"] for row in csv.DictReader(file)]

url = "https://opendata.rdw.nl/resource/a34c-vvps.json"

n_of_defects = 0
timer_start = perf_counter()

with open(f"data/{model}_defects.csv", "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["kenteken", "meld_datum_door_keuringsinstantie", "gebrek_identificatie", "aantal_gebreken_geconstateerd"])
    writer.writeheader()

    for start in range(0,len(plates),300):
        quoted_batch = ",".join(f"'{plate}'" for plate in plates[start:start+300])    
        params = {
            "$select": "kenteken, meld_datum_door_keuringsinstantie, gebrek_identificatie, aantal_gebreken_geconstateerd",
            "$where": f"kenteken in({quoted_batch})",
            "$limit": 300000,
        }
        response = requests.get(url, params=params, timeout=30)
        response.raise_for_status()
        batch_defects = response.json()

        print(len(batch_defects))
        n_of_defects += len(batch_defects)
        writer.writerows(batch_defects)

timer_end = perf_counter()
print(timer_end - timer_start)

print(n_of_defects)