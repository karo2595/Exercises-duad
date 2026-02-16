#Exercice 4

list5 = [2,4,6,7,8,7,6,4,12,13,33,34,36,76,100]
list6 = []
for num in range(len(list5)):
    if num % 2 == 0:
        list6.append(num)
print(list6)
