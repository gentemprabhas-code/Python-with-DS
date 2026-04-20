count = 0
n = 1

while count < 8:
    num = (2 ** n) - 1

    # prime check (optimized)
    is_prime = True
    if num < 2:
        is_prime = False
    else:
        for i in range(2, int(num ** 0.5) + 1):
            if num % i == 0:
                is_prime = False
                break

    if is_prime:
        print(num, end=" ")
        count += 1

    n += 1