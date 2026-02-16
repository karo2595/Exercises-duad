#Exercise 3
list_of_keys = ["access_level", "age"]
employee = {"name": "John", "email": "john@ecorp.com", "access_level": 5, "age": 28 }

for i in range(len(list_of_keys)):
    deleite_items = employee.pop(list_of_keys[i])
print(employee)
