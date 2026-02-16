#Exercise 4

def reverse(my_string):
    for index in range(len(my_string)-1, -1, -1):
        print(my_string[index])


string1 = "Training Season Over"
reverse(string1)