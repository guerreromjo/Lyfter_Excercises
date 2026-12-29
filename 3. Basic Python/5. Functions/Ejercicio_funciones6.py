# Cree una función que acepte un string con palabras separadas por un guion y retorne un string igual pero ordenado alfabéticamente.
# Hay que convertirlo a lista, ordenarlo, y convertirlo nuevamente a string.
# “python-variable-funcion-computadora-monitor” → “computadora-funcion-monitor-python-variable”

def sort_alphabetically(my_string):

    # print(my_string)
    
    my_list = my_string.split("-") # split() turns a string into a list using an specific separator ("-" in this case)
    # print(my_list)

    my_list.sort() # sort() sorts the elements in a list alphabetically
    # print(my_list)

    # Go back to a string
    my_new_string = "-".join(my_list)
    return(my_new_string)


print(sort_alphabetically("spider-chicken-cow-rabbit-dolphin"))