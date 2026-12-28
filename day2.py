while True:
    print("\n=== Day 2 Tasks ===")
    print("1. Personal Information")
    print("2. Add Two Numbers")
    print("3. Celsius to Fahrenheit")
    print("4. Average of Three Scores")
    print("5. Ask Name and Age")
    print("6. Exit")

    choice = input("Choose a task: ")

    if choice == "1":
        name = "Muasa Isah"
        age = 20
        score = 85.5
        is_student = True
        print(f"Name: {name}, Age: {age}, Score: {score}, Student: {is_student}")

    elif choice == "2":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))
        print("Sum =", num1 + num2)

    elif choice == "3":
        celsius = float(input("Enter Celsius: "))
        print("Fahrenheit =", (celsius * 9/5) + 32)

    elif choice == "4":
        s1 = float(input("Score 1: "))
        s2 = float(input("Score 2: "))
        s3 = float(input("Score 3: "))
        print("Average =", (s1 + s2 + s3) / 3)

    elif choice == "5":
        user_name = input("Enter your name: ")
        user_age = int(input("Enter your age: "))
        print(f"Hello {user_name}, you are {user_age} years old.")

    elif choice == "6":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")