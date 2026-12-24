import requests

url = "https://opendata.rdw.nl/resource/m9d7-ebf2.json"
params = {
    "$select": "kenteken, datum_eerste_toelating, handelsbenaming",
    "$where": "merk = 'TOYOTA' and handelsbenaming in ('YARIS', 'TOYOTA YARIS', 'TOYOTA YARIS HYBRID')",
    "$limit": 300000,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

print(len(response.json()))
#for car in response.json():
    #print(car["kenteken"], car["datum_eerste_toelating"], car["handelsbenaming"])