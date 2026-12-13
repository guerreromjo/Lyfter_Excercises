my_list = []
counter = 1

while counter <= 10:
    number = int(input("Enter a number: "))
    my_list.append(number)
    counter += 1

highest = max(my_list)

print("The list of numbers you entered is:", my_list)
print(f"The highest number is {highest}")