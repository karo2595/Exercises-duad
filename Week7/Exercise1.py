def add(num1, num2):
    return num1 + num2


def subtract(num1, num2):
    return num1 - num2


def multiply(num1, num2):
    return num1 * num2


def div(num1, num2):
    try:
        return num1 / num2
    except ZeroDivisionError:
        print("You cannot divide by 0")
        return None


def obtain_numbers(question):
    while True:
        try:
            return float(input(question))
        except ValueError:
            print("Input not valid. Please insert a valid value.")


def show_menu():
    print("\nCumulative calculator")
    print("Current result will be used as the first number.")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Clear result")
    print("6. Exit")

def main():

    result = 0.0
    while True:
        show_menu()
        print(f"\nCurrent result: {result}")
        option = input("Select an option: ")

        if option == "6":
            print("Leaving the calculator....")
            break

        if option == "5":
            result = 0.0
            print("Result cleared.")
            continue

        if option in ["1", "2", "3", "4"]:
            num2 = obtain_numbers("Write the second number: ")

            if option == "1":
                result = add(result, num2)

            elif option == "2":
                result = subtract(result, num2)

            elif option == "3":
                result = multiply(result, num2)

            elif option == "4":
                temp = div(result, num2)
                if temp is not None:
                    result = temp

            print(f"Actual result: {result}")

        else:
            print("¡¡Invalid option!! Try again and select a valid option to continue")
main()