import requests

url = "https://opendata.rdw.nl/resource/m9d7-ebf2.json"
params = {"merk": "TOYOTA", "handelsbenaming": "YARIS", "$limit": 5}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

for car in response.json():
    print(car["kenteken"], car["datum_eerste_toelating"])