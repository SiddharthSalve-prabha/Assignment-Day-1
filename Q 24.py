#Print numbers from 1 to 20, skipping all multiples of 3.

for i in range(1, 21):
    if i % 3 == 0:
        continue
    print(i)