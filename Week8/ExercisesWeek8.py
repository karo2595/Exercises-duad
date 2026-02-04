"""
def open_and_print_songs(file_name):
    with open(file_name, "r", encoding = "utf-8") as file:
        lines = file.readlines()
    
    songs = []
    for line in lines:
        new_list = line.strip()
        songs.append(new_list)
    songs.sort()

    with open("sorted_file.txt", "w", encoding = "utf-8") as new_file:
        for song in songs:
            new_file.write(song + "\n")

open_and_print_songs("Dua_songs.txt")
"""


import csv 
"""
def create_csv_file():

    headers = ["name", "gender","developer", "classification"]

    with open("videogames.csv", "w", newline="", encoding = "utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers)
        writer.writeheader()

        while True:
            print("Please enter the information about the games you want to save in the csv file, if you want to leave\n" \
            "the program type exit to quit the program")
            name = input("name: ")
            if name.lower() == "exit":
                break
            gender = input("gender: ")
            developer = input("developer: ")
            classification = input("classification: ")

            
            writer.writerow({
                    "name": name,
                    "gender": gender,
                    "developer": developer,
                    "classification": classification
                })

create_csv_file()

"""

"""
def create_csv_file():

    headers = ["name", "gender","developer", "classification"]

    with open("videogames.csv", "w", newline="", encoding = "utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=headers, dialect=csv.excel_tab)
        writer.writeheader()

        while True:
            print("Please enter the information about the games you want to save in the csv file, if you want to leave\n" \
            "the program type exit to quit the program")
            name = input("name: ")
            if name.lower() == "exit":
                break
            gender = input("gender: ")
            developer = input("developer: ")
            classification = input("classification: ")

            
            writer.writerow({
                    "name": name,
                    "gender": gender,
                    "developer": developer,
                    "classification": classification
                })

create_csv_file()

"""       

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





