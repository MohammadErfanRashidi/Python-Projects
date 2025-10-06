# Calculator

def calculator():
    print("1. +")
    print("2. -")
    print("3. *")
    print("4. /")

    while True:
        try:
            choice = input("Enter choice (1-4): ")
            if choice not in ['1', '2', '3', '4']:
                print("Invalid choice. Please try again.")
                continue
                
            a = float(input("a: "))
            b = float(input("b: "))

            if choice == '1':
                print(f"Result: {round((a + b), 2)}")
            elif choice == '2':
                print(f"Result: {round((a - b), 2)}")
            elif choice == '3':
                print(f"Result: {round((a * b), 2)}")
            elif choice == '4':
                if b == 0:
                    print("Error: Cannot divide by zero!")
                else:
                    print(f"Result: {round((a / b), 2)}")
                    
            another = input("Calculate again? (yes/no): ")
            if another.lower() != 'yes':
                break

        except ValueError:
            print("Invalid input. Please enter numbers only.")

if __name__ == "__main__":
    calculator()