# UNIT CONVERTER

while True:
    print("\n===== UNIT CONVERTER =====")
    print("1. Kilometer to Meter")
    print("2. Meter to Kilometer")
    print("3. Kilogram to Gram")
    print("4. Gram to Kilogram")
    print("5. Celsius to Fahrenheit")
    print("6. Fahrenheit to Celsius")
    print("7. Exit")

    choice = input("Enter your choice (1-7): ")

    if choice == "7":
        print("Thank you!")
        break

    value = float(input("Enter value: "))

    if choice == "1":
        print("Result:", value * 1000, "meters")

    elif choice == "2":
        print("Result:", value / 1000, "kilometers")

    elif choice == "3":
        print("Result:", value * 1000, "grams")

    elif choice == "4":
        print("Result:", value / 1000, "kilograms")

    elif choice == "5":
        fahrenheit = (value * 9 / 5) + 32
        print("Result:", fahrenheit, "°F")

    elif choice == "6":
        celsius = (value - 32) * 5 / 9
        print("Result:", celsius, "°C")

    else:
        print("Invalid Choice!")
