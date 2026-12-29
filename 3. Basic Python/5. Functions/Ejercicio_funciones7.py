# Cree una función que acepte una lista de números y retorne una lista con los números primos de la misma.
# [1, 4, 6, 7, 13, 9, 67] → [7, 13, 67]
# Tip 1: Investigue la lógica matemática para averiguar si un número es primo, y conviértala a código. No busque el código, eso no ayudaría.
# Tip 2: Aquí hay que hacer varias cosas (recorrer la lista, revisar si cada numero es primo, y agregarlo a otra lista).
# Así que lo mejor es agregar otra función para revisar si el numero es primo o no.

def is_prime(number):

    if number <= 1:
        return False

    for divisor in range (2, number):

        if number % divisor == 0: 
            return False
        
    return True


def return_prime_numbers(my_list):
    
    prime_list = []

    for number in my_list: 
        if is_prime(number) == True:
            prime_list.append(number)

    return prime_list


print(return_prime_numbers([1, 4, 6, 7, 13, 9, 67]))