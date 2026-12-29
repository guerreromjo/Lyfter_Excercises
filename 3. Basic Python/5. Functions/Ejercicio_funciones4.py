# Cree una función que le dé la vuelta a un string y lo retorne.
# Esto ya lo hicimos en iterables.
# “Hola mundo” → “odnum aloH”

def reverse_string(my_string):
    reverse = my_string [::-1]
    return reverse

print(reverse_string("Hola mundo"))