# Menu-driven program to display days of the week

while True:
    print("\n--- DAYS OF THE WEEK ---")
    print("1. Monday")
    print("2. Tuesday")
    print("3. Wednesday")
    print("4. Thursday")
    print("5. Friday")
    print("6. Saturday")
    print("7. Sunday")
    print("0. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        print("Day: Monday")
    elif choice == 2:
        print("Day: Tuesday")
    elif choice == 3:
        print("Day: Wednesday")
    elif choice == 4:
        print("Day: Thursday")
    elif choice == 5:
        print("Day: Friday")
    elif choice == 6:
        print("Day: Saturday")
    elif choice == 7:
        print("Day: Sunday")
    elif choice == 0:
        print("Program terminated")
        break
    else:
        print("Invalid choice")
