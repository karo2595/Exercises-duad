#Exercise 2

dict1 = {}
list_a = ["first_name", "last_name", "role"]
list_b = ["Karolina", "Ramos", "Software Engineer"]
for i in range(len(list_a)):
    key = list_a[i]
    value = list_b[i]
    dict1[key] = value
print(dict1)
