import csv

def export_csv(students):
    if not students:
        print("No students to export.")
        return

    with open("students.csv", "w", newline="", encoding="utf-8") as file:
        fieldnames = [
            "name",
            "section",
            "spanish",
            "english",
            "social_studies",
            "science"
        ]

        writer = csv.DictWriter(file, fieldnames=fieldnames)

        writer.writeheader()
        writer.writerows(students)

    print("Students exported successfully.")


def convert_grades(student):
    student["spanish"] = float(student["spanish"])
    student["english"] = float(student["english"])
    student["social_studies"] = float(student["social_studies"])
    student["science"] = float(student["science"])

    return student


def import_csv():
    students = []

    try:
        with open("students.csv", "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for student in reader:
                student = convert_grades(student)

                students.append(student)

        print("Students imported successfully.")

    except FileNotFoundError:
        print("No previously exported file found.")

    return students

