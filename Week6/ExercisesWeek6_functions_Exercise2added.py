#Exercise 1
"""
def tracklist():
    print("Training season, Maria and Ilusion")


def show_concert():
    print("Dua Lipa is currently on tour and she is doing the performance of the below songs: ")
    tracklist()


show_concert()
"""

#Exercise 2
"""
def sum_list(list1):
    sum = 0
    for num in list1:
        sum = sum  + num
    return sum

my_list = [4, 6, 2, 29]
sum_list(my_list)
print(sum_list(my_list))

"""
#Exercise 4

"""
def reverse(my_string):
    for index in range(len(my_string)-1, -1, -1):
        print(my_string[index])


string1 = "Training Season Over"
reverse(string1)

"""

#Exercise 5
"""

def counter (string):

    upperC = 0
    lowerC = 0

    for char in string:
        if char.isupper():
            upperC = upperC + 1
        elif char.islower():
            lowerC = lowerC + 1

    print(f"There are {upperC} upper cases and {lowerC} lower cases")

counter("I used to Play soccer WHEn I was Young")

"""

#Exercise 6
"""
def separate_string(string2):
    new_list = string2.split("-") #This is to convert the string to list divided with "-"
    print(f"This is the string converted as a list without order it {new_list}")

    new_list.sort() #This is to order the list
    print(new_list)
    result = "-".join(new_list)
    return result

string_to_order = "python-variable-funcion-computadora-monitor"
print(separate_string(string_to_order))

"""

#Exercise 7

def prime_number(num):
    if num <= 1: 
        return False

    for i in range(2,num):
        if num % i == 0:
            return False
    
    return True


def list_of_prime_numbers(list2):
    nums = []

    for i in list2:
        if prime_number(i):
            nums.append(i)

    return nums


list_of_numbers_provided = [1, 4, 6, 7, 13, 9, 67]
result = list_of_prime_numbers(list_of_numbers_provided)
print(result)


#Exercise 2
#a)
"""
def Function():
    My_example = "is this ok?"

print(My_example)

"""
#b)

number1 = 5

def my_function(): 
    
    global number1
    number1 = number1 + 1
    print(number1)

my_function()
