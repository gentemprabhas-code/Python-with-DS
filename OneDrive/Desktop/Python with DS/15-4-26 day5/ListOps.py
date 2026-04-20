def create_1d(n):
    return list(range(1, n+1))

def create_matrix(rows, cols, start):
    matrix = []
    num = start

    for i in range(rows):
        row = []
        for j in range(cols):
            row.append(num)
            num += 1
        matrix.append(row)

    return matrix