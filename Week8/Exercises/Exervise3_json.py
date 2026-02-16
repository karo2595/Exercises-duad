
import json

def read_pokemons():
    with open("pokemons.json", "r") as file:
        pokemons = json.load(file)
    return pokemons


def get_new_pokemon():
    name = input("Pokemon name (english): ")

    type_input = input("Type(s) (comma separated): ")
    types = type_input.split(",")

    hp = int(input("HP: "))
    attack = int(input("Attack: "))
    defense = int(input("Defense: "))
    sp_attack = int(input("Sp. Attack: "))
    sp_defense = int(input("Sp. Defense: "))
    speed = int(input("Speed: "))

    new_pokemon = {
        "name": {
            "english": name
        },
        "type": types,
        "base": {
            "HP": hp,
            "Attack": attack,
            "Defense": defense,
            "Sp. Attack": sp_attack,
            "Sp. Defense": sp_defense,
            "Speed": speed
        }
    }

    return new_pokemon


def save_pokemons(pokemons):
    with open("pokemons.json", "w") as file:
        json.dump(pokemons, file, indent=2)


def main():
    pokemons = read_pokemons()
    new_pokemon = get_new_pokemon()
    pokemons.append(new_pokemon)
    save_pokemons(pokemons)
    print("Pokemon added successfully!")

main()
