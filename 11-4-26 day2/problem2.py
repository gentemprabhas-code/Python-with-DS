num = int(input("Enter a number: "))

# print column headings
print("   ", end="")
for j in range(num, num + 10):
    print(j, end="   ")
print()

# print rows with row headings
for i in range(num, num + 10):
    print(i, end="  ")
    for j in range(num, num + 10):
        print(i * j, end=" ")
    print()