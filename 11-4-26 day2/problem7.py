n = int(input("Enter odd size: "))

if n % 2 == 0:
    print("Magic square only works for odd numbers")
else:
    magic = [[0]*n for _ in range(n)]

    i, j = 0, n // 2  # start position

    for num in range(1, n*n + 1):
        magic[i][j] = num

        new_i = (i - 1) % n
        new_j = (j + 1) % n

        if magic[new_i][new_j]:
            i = (i + 1) % n
        else:
            i, j = new_i, new_j

    print("\nMagic Square:")
    for row in magic:
        print(row)