import math

class Calculator:
    def add(self, a, b):
        return a + b

    def subtract(self, a, b):
        return a - b

    def multiply(self, a, b):
        return a * b

    def divide(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero!")
        return a / b

    def modulus(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot find modulus with zero!")
        return a % b

    def power(self, a, b):
        return a ** b

    def floor_division(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot do floor division by zero!")
        return a // b

    def square_root(self, a):
        if a < 0:
            raise ValueError("Cannot find square root of a negative number!")
        return math.sqrt(a)

    def percentage(self, a, b):
        if b == 0:
            raise ZeroDivisionError("Cannot calculate percentage with zero!")
        return (a / b) * 100


# Main Program
calc = Calculator()

while True:
    print("\n--- Calculator Menu ---")
    print("1. Addition")
    print("2. Subtraction")
    print("3. Multiplication")
    print("4. Division")
    print("5. Modulus")
    print("6. Power")
    print("7. Floor Division")
    print("8. Square Root")
    print("9. Percentage")
    print("10. Exit")

    choice = input("Enter your choice -> ")

    try:
        if choice == "1":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", calc.add(a, b))

        elif choice == "2":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", calc.subtract(a, b))

        elif choice == "3":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", calc.multiply(a, b))

        elif choice == "4":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", calc.divide(a, b))

        elif choice == "5":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", calc.modulus(a, b))

        elif choice == "6":
            a = float(input("Enter base number: "))
            b = float(input("Enter power: "))
            print("Result =", calc.power(a, b))

        elif choice == "7":
            a = float(input("Enter first number: "))
            b = float(input("Enter second number: "))
            print("Result =", calc.floor_division(a, b))

        elif choice == "8":
            a = float(input("Enter number: "))
            print("Result =", calc.square_root(a))

        elif choice == "9":
            a = float(input("Enter obtained value: "))
            b = float(input("Enter total value: "))
            print("Percentage =", calc.percentage(a, b), "%")

        elif choice == "10":
            print("Exiting Calculator...")
            break

        else:
            print("Invalid choice! Please try again.")

    except ValueError:
        print("Invalid input! Please enter numbers only.")

    except ZeroDivisionError as e:
        print("Error:", e)

    except Exception as e:
        print("Unexpected Error:", e)