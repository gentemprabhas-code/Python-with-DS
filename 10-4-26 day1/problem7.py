sum = 0

for i in range(1, 1000000):
    if (i % 5 == 0 or i % 7 == 0) and not (i % 5 == 0 and i % 7 == 0):
        sum += i

print("Sum:", sum)