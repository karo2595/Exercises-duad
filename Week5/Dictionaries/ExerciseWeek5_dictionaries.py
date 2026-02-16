#Exercise 1
dic1 = {"name": "Berlins hotel",
        "star_rating": 4,
        "rooms": [
           {
            "number" : 2,
            "floor": 2,
            "price": 200

           },
           {"number": 3,
            "floor": 3,
            "price" : 300
           }
        ]
    }

#Exercise 2

dict1 = {}
list_a = ["first_name", "last_name", "role"]
list_b = ["Karolina", "Ramos", "Software Engineer"]
for i in range(len(list_a)):
    key = list_a[i]
    value = list_b[i]
    dict1[key] = value
print(dict1)


#Exercise 3
list_of_keys = ["access_level", "age"]
employee = {"name": "John", "email": "john@ecorp.com", "access_level": 5, "age": 28 }

for i in range(len(list_of_keys)):
    deleite_items = employee.pop(list_of_keys[i])
print(employee)
