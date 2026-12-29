def get_number_of_students():
    while True:
        try:
            number_students = int(input("Specify the total number of students: "))

            if number_students > 0:
                return number_students

            print("Please enter a number greater than 0.")

        except ValueError:
            print("Please enter a valid number.")

# Test the function
# print(get_number_of_students())


def get_valid_grade(subject):
    while True:
        try:
            grade = float(input(f"Type the {subject} grade: "))

            if 0 <= grade <= 100:
                return grade

            print("The grade must be between 0 and 100.")

        except ValueError:
            print("Please enter a valid number.")

# Test the function
# print(get_valid_grade("English"))


def create_student():
    name = input("Type the name of the student: ")
    section = input("Type the section of the student: ")

    spanish_grade = get_valid_grade("Spanish")
    english_grade = get_valid_grade("English")
    social_studies_grade = get_valid_grade("Social Studies")
    science_grade = get_valid_grade("Science")

    student = {
        "name": name,
        "section": section,
        "spanish": spanish_grade,
        "english": english_grade,
        "social_studies": social_studies_grade,
        "science": science_grade
    }

    return student

# Test the function
#print(create_student())


def create_grades_list(students):
    total_students = get_number_of_students()

    counter = 1

    while counter <= total_students:
        student = create_student()

        students.append(student)

        counter += 1

    return students

# Test the function
# students = []
# create_grades_list(students)
# print(students)


def show_students(students):
    if not students:
        print("No students registered.")
        return

    for student in students:
        print("-------------------------")
        print(f"Name: {student['name']}")
        print(f"Section: {student['section']}")
        print(f"Spanish grade: {student['spanish']}")
        print(f"English grade: {student['english']}")
        print(f"Social Studies grade: {student['social_studies']}")
        print(f"Science grade: {student['science']}")

# Test the function
# students = []
# create_grades_list(students)
# show_students(students)


def calculate_average(student):
    total = (
        student["spanish"]
        + student["english"]
        + student["social_studies"]
        + student["science"]
    )

    average = total / 4

    return average


def sort_students_by_average(students):
    sorted_students = sorted(
        students,
        key=calculate_average,
        reverse=True
    )

    return sorted_students


def show_top_students(students):
    if not students:
        print("No students registered.")
        return

    sorted_students = sort_students_by_average(students)

    top_students = sorted_students[:3]

    print("Top 3 students:")

    for student in top_students:
        average = calculate_average(student)

        print(f"Name: {student['name']}")
        print(f"Average: {average:.2f}")
        print("-------------------------")


def calculate_general_average(students):
    total = 0

    for student in students:
        average = calculate_average(student)
        total += average

    try:
        general_average = total / len(students)
        print(f"General average: {general_average:.2f}")

    except ZeroDivisionError:
        print("No students registered.")