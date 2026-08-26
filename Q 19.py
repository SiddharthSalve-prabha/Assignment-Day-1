#Print the multiplication table of a user-input number.

num = int(input("Enter number: "))

for i in range(1, 11):
    print(num, "x", i, "=", num * i)