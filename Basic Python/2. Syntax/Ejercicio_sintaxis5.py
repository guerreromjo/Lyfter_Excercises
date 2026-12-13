# Dada n cantidad de notas de un estudiante, calcular:
# Cuantas notas tiene aprobadas (mayor a 70).
# Cuantas notas tiene desaprobadas (menor a 70).
# El promedio de todas.
# El promedio de las aprobadas.
# El promedio de las desaprobadas.


n = int(input("Type the number of grades from school: "))
counter = 1
approved_grades = 0
disapproved_grades = 0

sum_approved_grades = 0
sum_disapproved_grades = 0

average_grades = 0
average_approved = 0
average_disapproved = 0

while counter <= n:

    grade = int(input("Type your grade: "))

    if grade > 70:
        approved_grades += 1
        counter += 1
        sum_approved_grades = grade + sum_approved_grades

    else:
        disapproved_grades += 1
        counter += 1
        sum_disapproved_grades = grade + sum_disapproved_grades


#Average grades
average_grades = (sum_approved_grades + sum_disapproved_grades)/(approved_grades + disapproved_grades)

#Average approved
if approved_grades > 0:
    average_approved = sum_approved_grades/approved_grades
else: 
    average_approved = 0

#Average disapproved
if disapproved_grades > 0:
    average_disapproved = sum_disapproved_grades/disapproved_grades
else: 
    average_disapproved = 0


print(f"The average grades is: {average_grades}")
print(f"The average approved grades is: {average_approved}")
print(f"The average disapproved grades is: {average_disapproved}")