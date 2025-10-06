def celsius_to_fahrenheit(celsius):
    return (celsius * 9/5) + 32

def fahrenheit_to_celsius(fahrenheit):
    return (fahrenheit - 32) * 5/9

def main():
    temp = float(input("Enter the temperature: "))
    while True:
        unit = input("Is the temperature in celsius or fahrenheit?\n")
        if unit.lower() == "celsius":
            converted = celsius_to_fahrenheit(temp)
            print(f"{temp} celsius is {converted} fahrenheit.")
            break
        elif unit.lower() == "fahrenheit":
            converted = fahrenheit_to_celsius(temp)
            print(f"{temp} fahrenheit is {converted} celsius.")
            break
        else:
            print("Incorrect unit of temperature.\nChoose celsius or fahrenheit")
    
while True:
    try:
        if __name__ == "__main__":
            main()
        use_stop = input("Do you want to use the convertor again? (y/n) ")
        if use_stop.lower() != 'y':
            break
    except ValueError:
            print("Invalid input. Please enter numbers only.")