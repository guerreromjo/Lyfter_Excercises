number_one = int(input("Type the first number: "))
number_two = int(input("Type the second number: "))
number_three = int(input("Type the third number: "))

if number_one > number_two and number_one > number_three:
    print(f"{number_one} is the largest number")

elif number_two > number_one and number_two > number_three:
    print(f"{number_two} is the largest number")

elif number_three > number_one and number_three > number_two:
    print(f"{number_three} is the largest number")

elif number_one == number_two and number_one > number_three:
    print(f"{number_one} and {number_two} are the largest numbers") 

elif number_one == number_three and number_one > number_two:
    print(f"{number_one} and {number_three} are the largest numbers")

elif number_two == number_three and number_two > number_one:
    print(f"{number_two} and {number_three} are the largest numbers")

else:
    print(f"{number_one}, {number_two} and {number_three} are equal numbers")
