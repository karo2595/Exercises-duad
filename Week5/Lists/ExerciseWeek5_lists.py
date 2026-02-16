
#Exercise 1
"""
list1 =["You", "have", "you"]
list2 = ["can", "all", "want"]

for i in range(len(list1)) and range(len(list2)):
    print(list1[i],list2[i])
"""
#Exercise 2
"""""
my_string= "Training season over"

for char in range(len(my_string) - 1, -1, -1):
    print(my_string[char])

"""
#Exercise 3
"""
my_list = [2,2,3,4,5,6,7,25]
my_templist = my_list[0]
my_list[0]=my_list[-1]
my_list[-1]=my_templist
print(my_list)

"""

#Exercice 4
"""
list5 = [2,4,6,7,8,7,6,4,12,13,33,34,36,76,100]
list6 = []
for num in range(len(list5)):
    if num % 2 == 0:
        list6.append(num)
print(list6)

"""
#Exercice 5

list_of_numbers = []
for num in range(10):
    number = int(input( "Please, type 10 random numbers: "))
    list_of_numbers.append(number)
print(list_of_numbers)

highestNum = list_of_numbers[0]

for number in list_of_numbers:
    if number > highestNum:
        highestNum = number
print(f"The higest number of the last list is: {highestNum}") 


