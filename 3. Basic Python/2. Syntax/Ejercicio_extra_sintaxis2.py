time_seconds = int(input("Enter the time in seconds: "))

if time_seconds >= 600:
    print("Greater number")

else:
    print(f"To get to 10 minutes, you need {600 - time_seconds} more seconds.")