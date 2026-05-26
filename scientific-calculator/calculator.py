import math

print("=== Scientific Calculator ===")

while True:
    print("\nOperations:")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Trigonometry")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "6":
        print("Calculator Closed")
        break

    if choice in ["1", "2", "3", "4"]:
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        if choice == "1":
            print("Result =", num1 + num2)

        elif choice == "2":
            print("Result =", num1 - num2)

        elif choice == "3":
            print("Result =", num1 * num2)

        elif choice == "4":
            if num2 == 0:
                print("Cannot divide by zero")
            else:
                print("Result =", num1 / num2)

    elif choice == "5":
        angle = float(input("Enter angle (degrees): "))

        print("sin =", math.sin(math.radians(angle)))
        print("cos =", math.cos(math.radians(angle)))
        print("tan =", math.tan(math.radians(angle)))

    else:
        print("Invalid choice")