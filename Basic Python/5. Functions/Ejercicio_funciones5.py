# Cree una función que imprima el número de mayúsculas y el número de minúsculas en un string.
# “I love Nación Sushi” → “There’s 3 upper cases and 13 lower cases”

def print_number_upper_cases_and_lower_cases(my_string):

    number_upper_cases = 0
    number_lower_cases = 0
    
    for letter in my_string: 
        if letter.isupper():
            number_upper_cases += 1

        elif letter.islower():
            number_lower_cases += 1

    print(f"There's {number_upper_cases} upper cases and {number_lower_cases} lower cases")


print_number_upper_cases_and_lower_cases("I Love Tacos")