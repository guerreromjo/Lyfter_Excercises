import json

with open("9. JSON Handling/ropa.json", "r", encoding="utf-8") as archivo:
    ropa = json.load(archivo)

print(ropa)