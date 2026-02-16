import csv 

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