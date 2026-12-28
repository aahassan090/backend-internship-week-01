while True:
    print("\n=== Day 3 Tasks ===")
    print("1. Odd or Even")
    print("2. Grading System")
    print("3. Multiplication Table")
    print("4. List of Ten Students")
    print("5. Student Dictionary")
    print("6. Highest Number in a List")
    print("7. Password Attempts")
    print("8. Exit")

    choice = input("Choose a task: ")

    if choice == "1":
        num = int(input("Enter a number: "))
        if num % 2 == 0:
            print(num, "is Even")
        else:
            print(num, "is Odd")

    elif choice == "2":
        score = float(input("Enter score: "))
        if score >= 70:
            print("Grade: A")
        elif score >= 60:
            print("Grade: B")
        elif score >= 50:
            print("Grade: C")
        elif score >= 45:
            print("Grade: D")
        elif score >= 40:
            print("Grade: E")
        else:
            print("Grade: F")

    elif choice == "3":
        num = int(input("Enter a number: "))
        for i in range(1, 13):
            print(f"{num} x {i} = {num * i}")

    elif choice == "4":
        students = ["Ali", "Fatima", "Musa", "Aisha", "Ibrahim",
                    "Maryam", "Yusuf", "Hauwa", "Usman", "Zainab"]
        for student in students:
            print(student)

    elif choice == "5":
        student = {
            "name": "Muasa Isah",
            "department": "Software Engineering",
            "level": 400
        }
        print(student["name"])
        print(student)

    elif choice == "6":
        numbers = [10, 45, 23, 89, 12, 67]
        print("Numbers:", numbers)
        print("Highest number is:", max(numbers))

    elif choice == "7":
        correct_password = "1234"
        attempts = 3
        while attempts > 0:
            password = input("Enter password: ")
            if password == correct_password:
                print("Login successful!")
                break
            else:
                attempts -= 1
                print("Wrong password. Attempts left:", attempts)
        if attempts == 0:
            print("Account locked!")

    elif choice == "8":
        print("Goodbye!")
        break

    else:
        print("Invalid choice")