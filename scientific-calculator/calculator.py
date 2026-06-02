import math

def add(a, b):
    return a + b

def subtract(a, b):
    return a - b

def multiply(a, b):
    return a * b

def divide(a, b):
    if b == 0:
        return "Cannot divide by zero"
    return a / b

while True:
    print("\n=== Scientific Calculator ===")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Trigonometry (Sin, Cos, Tan)")
    print("6. Pi Value")
    print("7. Degree to Radian")
    print("8. Radian to Degree")
    print("9. Square Root")
    print("10. Power")
    print("11. Factorial")
    print("12. Exit")

    choice = input("Enter your choice: ")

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
        angle = float(input("Enter angle in degrees: "))
        print("sin =", math.sin(math.radians(angle)))
        print("cos =", math.cos(math.radians(angle)))
        print("tan =", math.tan(math.radians(angle)))

    elif choice == "6":
        print("Pi =", math.pi)

    elif choice == "7":
        degree = float(input("Enter degree: "))
        print("Radian =", math.radians(degree))

    elif choice == "8":
        radian = float(input("Enter radian: "))
        print("Degree =", math.degrees(radian))

    elif choice == "9":
        num = float(input("Enter number: "))
        print("Square Root =", math.sqrt(num))

    elif choice == "10":
        base = float(input("Enter base: "))
        exponent = float(input("Enter exponent: "))
        print("Result =", math.pow(base, exponent))

    elif choice == "11":
        num = int(input("Enter a positive integer: "))
        print("Factorial =", math.factorial(num))

    elif choice == "12":
        print("Calculator Closed")
        break

    else:
        print("Invalid Choice. Try Again.")
  
