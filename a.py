m = input("Did you have a medical cause of Y or N: ")
a = int(input("Enter the attendance of the student: "))

if m== 'Y':
    print("You are allowed")
else:
    if a>=75:
        print("Allowed")
    else:
        print("Not allowed")