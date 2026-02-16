#Exercise 5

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