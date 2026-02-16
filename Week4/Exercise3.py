#Exercise 3


import random
random_number = random.randint(1, 10)
number = int(input('Adivina el nuemero secreto. Digite un numero: '))
while number != random_number:
    print('Numero erroneo')
    number = int(input('Digite un nuevo numero '))
if number == random_number:
    print('Excelente, adivinaste el numero')
