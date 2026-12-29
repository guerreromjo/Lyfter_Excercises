def show_menu():
    print("\n===== STUDENT MANAGEMENT SYSTEM =====")
    print("1. Register students")
    print("2. Show all students")
    print("3. Show top 3 students")
    print("4. Show general average")
    print("5. Export students to CSV")
    print("6. Import students from CSV")
    print("7. Exit")


def get_menu_option():
    while True:
        try:
            option = int(input("Select an option (1-7): "))

            if 1 <= option <= 7:
                return option

            print("Please select a number between 1 and 7.")

        except ValueError:
            print("Please enter a valid number.")