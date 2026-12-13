# Cree una función que retorne la suma de todos los números de una lista.
# La función va a tener un parámetro (la lista) y retornar un número (la suma de todos sus elementos).
# [4, 6, 2, 29] → 41

def sum_of_numbers(my_list):

            total = sum(my_list)
            return total          


print(sum_of_numbers([4, 6, 2, 29]))