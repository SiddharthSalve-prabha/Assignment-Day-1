#Create a simple calculator using if-elif-else.
#Operations:
#Addition
#Subtraction
#Multiplication
#Division

a = float(input("Enter first number: "))
b = float(input("Enter second number: "))

op = input("Enter operation (+,-,*,/): ")

if op == "+":
    print(a + b)
elif op == "-":
    print(a - b)
elif op == "*":
    print(a * b)
elif op == "/":
    print(a / b)
else:
    print("Invalid operation")