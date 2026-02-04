
#Exercise 2

"""
i="hello" + "bye"
print(i)

#ii = "hello" + 2
#print(ii)

#iii= 7 + "string"
#print(iii)

kr= [2,4,3]
ys = [5,6,8]
sumlist = kr + ys
print(sumlist)

#string_lista = "karo" + kr
#print(string_lista)

float_int = 0.5 + 5
print(float_int)

bool1 = True
bool2 = True
sum_bool = bool1 + bool2
print(sum_bool)
"""
"""
name = input('What is your name? ')
last_name = input ('What is your last name ? ')
age = int(input('How old are you? '))
if age <= 2:
    print('You are a baby')
elif age <= 10 :
    print('You are a preadolescent')
elif age <= 17:
    print('You are a teenager')
elif age <= 25:
    print('You are a young adult')
elif age <= 59:
    print('You are an adult')
else:
    print('You are a senior')

"""

#Exercise 3

"""
import random
random_number = random.randint(1, 10)
number = int(input('Adivina el nuemero secreto. Digite un numero: '))
while number != random_number:
    print('Numero erroneo')
    number = int(input('Digite un nuevo numero '))
if number == random_number:
    print('Excelente, adivinaste el numero')

"""
#Ejercicio 4

"""
num1 = int(input("Write number 1: "))
num2 = int(input("Write number 2: "))
num3 = int(input("Write number 3: "))

if num1 > num2:
    num_highest1=num1
else:
    num_highest1=num2

if num3> num_highest:
    num_highest=num3

print(f"The highest number is {num_highest}")

"""

#Exercise 4

"""
print("Write three numbers below: ")
num1=int(input("Write num1: "))
num2=int(input("Write num2: "))
num3=int(input("Write num3: "))

num_highest= num1

if num2 > num_highest:
    num_highest = num2

if num3 > num_highest:
    num_highest = num3
    print(f"The highest number is: {num_highest}")

"""


#Exercise 5
"""
scores = []

print("Write the scores you got, when you have finished, please type -1 ")
while True:
    scores1 = int(input("Enter a score: "))
    if scores1 == -1:
        break
    scores.append(scores1)

approved_scores = 0
failed_scores = 0
for score in scores:
    if score >= 70:
        approved_scores = approved_scores + 1

    if score < 70:
        failed_scores = failed_scores + 1

print(f"You have {approved_scores} approved scores!")
print(f"You have {failed_scores} failed scores")

sum_approved = 0
for score in scores:
    if score > 70:
        sum_approved = sum_approved + score
        average_approved = sum_approved / approved_scores
        print(f"The average of the approved scores is: {average_approved}")

if score < 70:
    print("You dont have approved scores, there is no existing average for this")

sum_failed = 0
for score in scores:
    if score < 70:
        sum_failed = sum_failed + score
        average_failed = sum_failed / failed_scores
print(f"The average of the failed scores is: {average_failed}")
if score > 70:
    print("You dont have failed scores, there is no average for this")

sum_scores = 0
number_of_scores = 0

for score in scores:
    sum_scores = sum_scores + score
    number_of_scores = number_of_scores + 1

prom_scores = sum_scores / number_of_scores
print(f"The average of the total score is: {prom_scores}")

"""