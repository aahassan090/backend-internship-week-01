# WEEK 1 

# ===== DAY 1 =====
def day1():
    print("Hello, Backend Development!")
    name = input("Enter your name: ")
    print(f"Welcome to the internship, {name}!")
    print(f"Name: {name}, Institution: Bayero University Kano, Caree Goal: Full Stack Developer")


# ===== DAY 2 =====
def day2():
    name = input("Enter your name: ")
    age = int(input("Enter your age: "))
    a = float(input("Enter first number: "))
    b = float(input("Enter second number: "))
    print(f"Name: {name}, Age: {age}")
    print(f"Addition: {a + b}")
    celsius = float(input("Enter Celsius: "))
    print(f"Fahrenheit: {(celsius * 9/5) + 32}")

# ===== DAY 3 =====
def day3():
    score = int(input("Enter your score: "))
    if score >= 70:
        print("Grade: A")
    elif score >= 60:
        print("Grade: B")
    elif score >= 50:
        print("Grade: C")
    else:
        print("Grade: F")
   
    students = ["Ali", "Musa", "Fatima", "Aisha", "Usman", "Zainab", "Ibrahim", "Hassan", "Maryam", "Yusuf"]
    for s in students:
        print(s)

# ===== DAY 4 =====
def calculate_total(price, quantity):
    return price * quantity

def day4():
    try:

        price = float(input("Enter price: "))
        qty = int(input("Enter quantity: "))
        print(f"Total: {calculate_total(price, qty)}")
    except ValueError:
        print("Please enter a valid number.")

# ===== MENU -  ===
while True:
    print("\n===== WEEK 1 - MAIN.PY =====")
    print("1. Day 1")
    print("2. Day 2")
    print("3. Day 3")
    print("4. Day 4")
    print("5. Exit")
    choice = input("Select an option: ")

    if choice == "1":
        day1()
    elif choice == "2":
        day2()
    elif choice == "3":
        day3()
    elif choice == "4":
        day4()
    elif choice == "5":
        print("Bye!")
        break
    else:
        print("Invalid choice!")