import random
random_number =  (random.randint(1, 10))

random_number_selection = int ( input ("Type a number between 1 and 10: "))

while random_number_selection != random_number:
    print ("You didn't guess the number, try again!")
    random_number_selection = int ( input ("Type a different number between 1 and 10: "))


print (f"Congrats! You guessed the number! {random_number}")