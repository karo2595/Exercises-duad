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

