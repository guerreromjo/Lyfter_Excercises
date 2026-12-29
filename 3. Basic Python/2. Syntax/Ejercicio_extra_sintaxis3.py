number = int(input("Enter a number: "))
counter = 1
sum = 0

while counter <= number:  # 1           2
    counter += 1          # 1+1=2       2+1=3
    sum = counter + sum   # 2+0=2       3+2=5 

print(f"The sum of all numbers from 1 to {number} is {sum}")