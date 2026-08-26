#Take 5 numbers from the user and store them in a list.

numbers = []

for i in range(5):
    num = int(input("Enter number: "))
    numbers.append(num)

print(numbers)