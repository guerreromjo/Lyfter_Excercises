name = input("Type a name: ")
last_name = input("Type their last name: ")
age = int(input("Type their age: "))

if age < 2: 
    print(f"{name} {last_name} is a baby")

elif age >= 2 and age < 12:
    print(f"{name} {last_name} is a child")

elif age >= 12 and age < 14:
    print(f"{name} {last_name}   is a preadolescent")

elif age >= 14 and age < 18:
    print(f"{name} {last_name} is a teenager")

elif age >= 18 and age < 30:
    print(f"{name} {last_name} is a young adult")

elif age >= 30 and age < 60:
    print(f"{name} {last_name} is an adult")

else:
    print(f"{name} {last_name}   is an elderly adult")