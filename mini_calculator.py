# Ibrahim 
# program for a calculator

def add(x, y):
    return x + y

def subtract(x, y):
    return x - y


def multiply(x, y):
    return x * y

def divide(x, y):
    try:
        return x / y
    except:
        return 0

while True:
    print("1. addition")
    print("2. subtraction")
    print("3. multiplication")
    print("4. division")
    print("5. exit")

    try:
        choice = int(input("Enter a number in the menu"))
    except:
        print("error: choose a number in the menu!")
        continue
    
    if choice == 5:
        print("Thank you for using our program, come back soon...")
        exit()
    try:
        num1 = int(input("Enter your first number:"))
        num2 = int(input("Enter your second number:"))
    except:
        print("One of your two numbers is not a number, enter a correct input:")
        continue

    if choice == 1:
        a = add(num1, num2)
        print(f"Your addition of {num1} and {num2} is {a}")
    elif choice == 2:
        s = subtract(num1,  num2)
        print(f"The subtraction of {num1} and {num2} is {s}")
    elif choice == 3:
        m = multiply(num1, num2)
        print(f"The multiplication of {num1} and {num2} is {m}")
    elif choice == 4:
        d = divide(num1, num2)
        print(f"The division of {num1} by {num2} is {d}")
    else:
        print("Incorrect choice, choose from one to five:")