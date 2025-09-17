import math

def show_menu():
    print("Scientific Calculator")
    print("Choose an operation:")
    print("1. Addition (+)")
    print("2. Subtraction (-)")
    print("3. Multiplication (*)")
    print("4. Division (/)")
    print("5. Power (x^y)")
    print("6. Square root")
    print("7. Sine")
    print("8. Cosine")
    print("9. Tangent")
    print("0. Exit")

def main():
    while True:
        show_menu()
        choice = input("Enter your choice (0-9): ")
        
        if choice == '0':
            print("Exiting calculator.")
            break
        
        elif choice in ['1','2','3','4','5']:
            x = float(input("Enter first number: "))
            y = float(input("Enter second number: "))
            if choice == '1':
                print("Result:", x + y)
            elif choice == '2':
                print("Result:", x - y)
            elif choice == '3':
                print("Result:", x * y)
            elif choice == '4':
                if y != 0:
                    print("Result:", x / y)
                else:
                    print("Error: Division by zero.")
            elif choice == '5':
                print("Result:", math.pow(x, y))
        
        elif choice == '6':
            x = float(input("Enter number: "))
            if x >= 0:
                print("Result:", math.sqrt(x))
            else:
                print("Error: Cannot take square root of negative number.")
        
        elif choice in ['7','8','9']:
            x = float(input("Enter angle in degrees: "))
            rad = math.radians(x)
            if choice == '7':
                print("Result:", math.sin(rad))
            elif choice == '8':
                print("Result:", math.cos(rad))
            elif choice == '9':
                print("Result:", math.tan(rad))
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()