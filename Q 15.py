#Take age as input and determine:
#Child
#Teenager
#Adult
#Senior Citizen

age = int(input("Enter age: "))

if age <= 12:
    print("Child")
elif age <= 19:
    print("Teenager")
elif age <= 59:
    print("Adult")
else:
    print("Senior Citizen")