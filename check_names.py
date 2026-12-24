import requests

url = "https://opendata.rdw.nl/resource/m9d7-ebf2.json"
params = {
    "$select": "handelsbenaming, count(*) as n",
    "$where": "merk = 'RENAULT' and handelsbenaming like '%CLIO%'",
    "$group": "handelsbenaming",
    "$order": "n desc",
    "$limit": 10,
}

response = requests.get(url, params=params, timeout=30)
response.raise_for_status()

for car in response.json():
    print(car["handelsbenaming"], car["n"])