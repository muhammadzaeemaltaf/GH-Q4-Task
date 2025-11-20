def add(x, y):
    return x + y

def subtract(x, y):
    return x - y

def multiply(x, y):
    return x * y

def divide(x, y):
    if y == 0:
        return "Error! Division by zero."
    return x / y

def main():
    print("Simple CLI Calculator")
    while True:
        print("\nSelect operation:")
        print("1. Add")
        print("2. Subtract")
        print("3. Multiply")
        print("4. Divide")
        print("5. Exit")

        choice = input("Enter choice(1/2/3/4/5): ")

        if choice in ('1', '2', '3', '4'):
            try:
                num1_str = input("Enter first number: ")
                try:
                    num1 = int(num1_str)
                except ValueError:
                    num1 = float(num1_str)

                num2_str = input("Enter second number: ")
                try:
                    num2 = int(num2_str)
                except ValueError:
                    num2 = float(num2_str)
            except ValueError:
                print("Invalid input. Please enter numbers only.")
                continue

            if choice == '1':
                print(num1, "+", num2, "=", add(num1, num2))
            elif choice == '2':
                print(num1, "-", num2, "=", subtract(num1, num2))
            elif choice == '3':
                print(num1, "*", num2, "=", multiply(num1, num2))
            elif choice == '4':
                print(num1, "/", num2, "=", divide(num1, num2))
        elif choice == '5':
            print("Exiting calculator.")
            break
        else:
            print("Invalid input. Please enter a valid choice.")

if __name__ == "__main__":
    main()
