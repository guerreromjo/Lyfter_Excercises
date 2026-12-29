# Experimente con el concepto de scope:
# Intente acceder a una variable definida dentro de una función desde afuera.


def print_phrase_one(): 
    word = "dog"
    print("My favorite animal is the cat")

# print(word) # word is not defined, so it's not going to work


# Intente acceder a una variable global desde una función y cambiar su valor.

number = 4

def print_number(): 
    global number
    number = 6
    print(number)

print_number()