#Take marks as input and print grade:
#A → 90 and above
#B → 75 to 89
#C → 50 to 74
#Fail → below 50

marks = int(input("Enter marks: "))

if marks >= 90:
    print("A")
elif marks >= 75:
    print("B")
elif marks >= 50:
    print("C")
else:
    print("Fail")