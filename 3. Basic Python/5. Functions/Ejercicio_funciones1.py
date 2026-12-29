# Cree dos funciones que impriman dos cosas distintas, y haga que la primera llame la segunda.

def print_phrase_one():
    print("I hate Rodrigo Chaves")
    print_phrase_two()


def print_phrase_two():
    print("Hello world")


print_phrase_one()
print_phrase_two() # Test: it repeats