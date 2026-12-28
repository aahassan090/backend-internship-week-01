from math_functions import add, subtract, multiply, divide
from math_functions import rectangle_area, is_prime, celsius_to_fahrenheit

while True:
    print("\n=== Day 4 Calculator ===")
    print("1. Add")
    print("2. Subtract")
    print("3. Multiply")
    print("4. Divide")
    print("5. Rectangle Area")
    print("6. Check Prime Number")
    print("7. Celsius to Fahrenheit")
    print("8. Exit")

    choice = input("Choose: ")

    try:
        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", add(a, b))

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", subtract(a, b))

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", multiply(a, b))

        elif choice == "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", divide(a, b))

        elif choice == "5":
            length = float(input("Enter length: "))
            width = float(input("Enter width: "))
            print("Area =", rectangle_area(length, width))

        elif choice == "6":
            num = int(input("Enter a number: "))
            if is_prime(num):
                print(num, "is a prime number")
            else:
                print(num, "is not a prime number")

        elif choice == "7":
            celsius = float(input("Enter Celsius: "))
            print("Fahrenheit =", celsius_to_fahrenheit(celsius))

        elif choice == "8":
            print("Goodbye!")
            break

        else:
            print("Invalid choice")

    except ValueError:
        print("Please enter a valid number.")
    except ZeroDivisionError:
        print("Cannot divide by zero.")