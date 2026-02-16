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
