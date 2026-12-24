import requests

url = "https://opendata.rdw.nl/resource/hx2c-gt7k.json"
params = {"$limit": 5000}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

descriptions = response.json()

print(len(descriptions))

lookup = {}

for description in descriptions:
    lookup[description["gebrek_identificatie"]] = description["gebrek_omschrijving"]

#Printing the date and description for all 8 defects of 01NRXT:

defects_url = "https://opendata.rdw.nl/resource/a34c-vvps.json"
params = {"kenteken": "01NRXT"}

defects_response = requests.get(defects_url, params=params, timeout=30)
defects_response.raise_for_status()

defects = defects_response.json()

for defect in defects:
    print(lookup[defect["gebrek_identificatie"]], defect["meld_datum_door_keuringsinstantie"])