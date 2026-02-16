#Exercice 2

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