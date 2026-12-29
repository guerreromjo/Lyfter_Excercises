# 2. Cree un programa que cree un diccionario usando dos listas del mismo tamaño, usando una para sus keys, y la otra para sus values.
# Ejemplos:
# list_a = [’first_name’, ‘last_name’, ‘role’]
# list_b = [’Alek’, ‘Castillo’, ‘Software Engineer’]
# {’first_name’: ‘Alek’, ‘last_name’: ‘Castillo’, ‘role’: ‘Software Engineer’}

list_a = ["first_name", "last_name", "age"]
list_b = ["Maria", "Guerrero", 30]

personal_information = {}

counter = 0

while counter < len(list_a):
    personal_information[list_a[counter]] = list_b[counter]
    counter += 1

print(personal_information)