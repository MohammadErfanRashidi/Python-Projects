def calculate_compound_interest(principal, rate, time, n):
    amount = principal * (1 + rate / n) ** (n * time)
    return amount

def main():
            principal = float(input("Enter the principal amount: "))
            rate = float(input("Enter the annual interest rate (in %): ")) / 100
            time = float(input("Enter the time in years: "))
            n = int(input("Enter the number of times interest is compounded per year: "))
            total_amount = calculate_compound_interest(principal, rate, time, n)
            print(f"The total amount after {time} years is: {total_amount:.2f}")

if __name__ == "__main__":
    while True:
        try:
            main()
            again = input("Do you want to calculate again? (yes/no): ").strip().lower()
            if again != 'yes':
                break
        except:
            print("You inserted a wrong value.")