# Weight Convertor 

def kg_to_pounds(kg):
    return kg * 2.20462

def pounds_to_kg(pounds):
    return pounds / 2.20462

def main():
    weight = float(input("Enter weight: "))
    unit = input("Is this weight in (kg) or (lbs)? ").strip().lower()

    if unit == 'kg':
        converted = kg_to_pounds(weight)
        print(f"{weight} kg is equal to {converted:.2f} lbs")
    elif unit == 'lbs':
        converted = pounds_to_kg(weight)
        print(f"{weight} lbs is equal to {converted:.2f} kg")
    else:
        print("Invalid unit. Please enter 'kg' or 'lbs'.")

while True:
    if __name__ == "__main__":
        main()
    use_stop = input("Do you want to use the convertor again? (y/n) ")
    if use_stop.lower() != 'y':
        break