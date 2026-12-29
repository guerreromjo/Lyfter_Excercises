number1 = int(input("Enter the first number: "))
number2 = int(input("Enter the second number: "))
number3 = int(input("Enter the third number: "))

if number1 == 30 or number2 == 30 or number3 == 30:
    print("Correct! One of the numbers is 30")

elif number1 + number2 + number3 == 30:
    print("Correct! The sum of the numbers is 30")

else:
    print("Incorrect! None of the numbers is 30 and their sum is not equal to 30")

