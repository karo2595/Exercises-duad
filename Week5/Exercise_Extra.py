
list1 = []
for num in range(10):
    num1 = int(input("Please, the numbers to create the list: "))
    list1.append(num1)
num2 = int(input("Enter the number that you wanna identify and count how many times was entered in the previous list created: "))
print(list1)

Repeted_Number = 0
for number in list1:
    if number == num2:
        Repeted_Number = Repeted_Number + 1
print(f"The number {num2} appears {Repeted_Number} times in the previous list")


#Exercise2

my_list = [3, 6, 2, 0, 4]

all_positive = True
for numb in my_list:
    if numb <= 0:
      print("There is at least one negative or a cero number")
      all_positive = False
      break

if all_positive:
   print("All numbers are positives")


#Exercise3

my_list2 = [9, 4, 7, 1, 5]

minim_number = my_list2[0]

for num in my_list2:
    if num < minim_number:
        minim_number = num
print(f"The min number is {minim_number}")

#Exercise4
