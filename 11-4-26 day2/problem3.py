num = int(input("Enter a number: "))
count = 0
n = num + 1

while count < 25:
    is_prime = True

    for i in range(2, n):
        if n % i == 0:
            is_prime = False
            break

    if is_prime:
        print(n, end=" ")
        count += 1

    n += 1