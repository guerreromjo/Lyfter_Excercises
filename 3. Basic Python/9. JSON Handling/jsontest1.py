import json

ropa = {
    "prenda": "Camiseta",
    "color": "Azul",
    "talla": "M",
    "precio": "15.99 USD"
}

with open("9. JSON Handling/ropa.json", "w", encoding="utf-8") as archivo:
    json.dump(ropa, archivo, indent=4)