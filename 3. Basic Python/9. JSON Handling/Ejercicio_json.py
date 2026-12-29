import json

def read_json(file_path):
    with open(file_path, "r", encoding="utf-8") as archivo:
        pokemon = json.load(archivo)
    return pokemon  


def insert_new_pokemon():
    name = (input("Enter the name of the pokemon: "))
    pokemon_type = (input("Enter the type of the pokemon: "))
    level = int(input("Enter the level of the pokemon: "))
    weight_kg = float(input("Enter the weight of the pokemon in kg: "))
    is_shiny = input("Is the pokemon shiny? (yes/no): ").lower() == "yes"
    held_item = (input("Enter the held item of the pokemon: "))

    new_pokemon = {
        "name": name,
        "type": pokemon_type,
        "level": level,
        "weight_kg": weight_kg,
        "is_shiny": is_shiny,
        "held_item": held_item
    }
    return new_pokemon


def write_json(file_path, data):
    with open(file_path, "w", encoding="utf-8") as archivo:
        json.dump(data, archivo, indent=4)


def main():
    file_path = "9. JSON Handling/pokemon.json"
    
    pokemon_data = read_json(file_path)

    new_pokemon = insert_new_pokemon()
    pokemon_data.append(new_pokemon)

    write_json(file_path, pokemon_data)


main ()