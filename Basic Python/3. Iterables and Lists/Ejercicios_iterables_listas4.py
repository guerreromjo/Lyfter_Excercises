my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9]
even_list = []

for numbers in my_list:
    if numbers % 2 == 0:
        even_list.append(numbers)

print(even_list)