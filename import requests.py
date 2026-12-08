import requests
url = "https://pokeapi.co/api/v2/pokemon/pikachu"
response = requests.get(url,timeout=10)
if response.status_code == 200:
  data=response.json()

print("name:",data["name"])
print("height:",data["height"])
print("height:",data["height"])

