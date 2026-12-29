# Cree una calculadora por linea de comando. Esta debe de tener un número actual, y un menú para decidir 
# qué operación hacer con otro número:
# 1. Suma
# 2. Resta
# 3. Multiplicación
# 4. División
# 5. Borrar resultado
# Al seleccionar una opción, el usuario debe ingresar el nuevo número a sumar, restar, multiplicar, o dividir 
# por el actual. El resultado debe pasar a ser el nuevo numero actual.
# Debe de mostrar mensajes de error si el usuario selecciona una opción invalida, o si ingresa un número 
# invalido a la hora de hacer la operación.


def get_number_input(prompt):
    while True:
        try:
            number = int(input(prompt))
            return number
        
        except ValueError as e:
            print(f"Error [ValueError]: Please enter a valid number. Details: {e}")


def addition(first_number): 
            
    second_number = get_number_input("Enter the number you want to add: ")
    return first_number + second_number


def subtraction(first_number):
    second_number = get_number_input("Enter the number you want to subtract: ")
    return first_number - second_number


def multiplication (first_number):
    second_number = get_number_input("Enter the number you want to multiply: ")
    return first_number * second_number


def division (first_number):
    while True: 
        second_number = get_number_input("Enter the number you want to divide: ")

        if second_number == 0:
            print("Error: You cannot divide by zero. Please enter a different number than 0.")
            continue

        return first_number / second_number 



def clear_result():
    
    print ("The result has been cleared. The current number is now 0.")
    first_number = 0
    return first_number


def main ():
    
    while True:
        try:
            first_number = int((input("Enter the first number: ")))
            break

        except ValueError as e: 
            print(f"Error [ValueError]: You must enter a number. Details: {e}")
    
    
    while True:
            user_choice = (input("Enter the name of the operation you want to perform: addition, subtraction, multiplication, division, clear, exit: "))
            
            if user_choice.lower() == "addition": 
                result = addition(first_number)
                print(f"The result of the addition is {result}")
                first_number = result
                
                
            elif user_choice.lower() == "subtraction":
                result = subtraction(first_number)
                print(f"The result of the subtraction is {result}")
                first_number = result
                

            elif user_choice.lower() == "multiplication":
                result = multiplication(first_number)
                print(f"The result of the multiplication is {result}")
                first_number = result
                
                
            elif user_choice.lower() == "division":
                result = division(first_number)
                print(f"The result of the division is {result}")
                first_number = result


            elif user_choice.lower() == "clear":
                first_number = clear_result()
                print(f"Result cleared. The result is now {first_number}")


            elif user_choice.lower() == "exit":
                print("Bye!")
                break


            else:
                print("Invalid operation, select again one of the options.")

main ()