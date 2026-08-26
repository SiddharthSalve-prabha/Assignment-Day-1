#Print a multiplication table from 1 to 5 using nested loops.

for i in range(1, 6):
    for j in range(1, 11):
        print(i, "x", j, "=", i * j)
    print()