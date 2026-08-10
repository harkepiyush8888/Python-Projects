# PATTERN PRINTING APP

while True:
    print("\n===== PATTERN PRINTING APP =====")
    print("1. Square Pattern")
    print("2. Right Triangle")
    print("3. Inverted Triangle")
    print("4. Pyramid Pattern")
    print("5. Exit")

    choice = input("Enter your choice (1-5): ")

    if choice == "5":
        print("Thank you!")
        break

    rows = int(input("Enter number of rows: "))

    if choice == "1":
        for i in range(rows):
            for j in range(rows):
                print("*", end=" ")
            print()

    elif choice == "2":
        for i in range(1, rows + 1):
            for j in range(i):
                print("*", end=" ")
            print()

    elif choice == "3":
        for i in range(rows, 0, -1):
            for j in range(i):
                print("*", end=" ")
            print()

    elif choice == "4":
        for i in range(rows):
            print(" " * (rows - i - 1), end="")
            print("* " * (i + 1))

    else:
        print("Invalid Choice!")
