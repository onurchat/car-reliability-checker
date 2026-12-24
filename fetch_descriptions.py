import requests

url = "https://opendata.rdw.nl/resource/hx2c-gt7k.json"
params = {"gebrek_identificatie": "361"}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

descriptions = response.json()

print(len(descriptions))

for description in descriptions:
    print(description["gebrek_identificatie"], description["gebrek_omschrijving"])