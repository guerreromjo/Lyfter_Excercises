from menu import show_menu, get_menu_option
from data import export_csv, import_csv
from actions import (
    create_grades_list,
    show_students,
    show_top_students,
    calculate_general_average
)


def main():
    students = []

    while True:
        show_menu()

        option = get_menu_option()

        if option == 1:
            create_grades_list(students)

        elif option == 2:
            show_students(students)

        elif option == 3:
            show_top_students(students)

        elif option == 4:
            calculate_general_average(students)

        elif option == 5:
            export_csv(students)

        elif option == 6:
            imported_students = import_csv()

            if imported_students:
                students = imported_students

        elif option == 7:
            print("Program ended.")
            break


if __name__ == "__main__":
    main()