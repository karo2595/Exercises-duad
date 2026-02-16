#Exercise 6

def separate_string(string2):
    new_list = string2.split("-") #This is to convert the string to list divided with "-"
    print(f"This is the string converted as a list without order it {new_list}")

    new_list.sort() #This is to order the list
    print(new_list)
    result = "-".join(new_list)
    return result

string_to_order = "python-variable-funcion-computadora-monitor"
print(separate_string(string_to_order))
