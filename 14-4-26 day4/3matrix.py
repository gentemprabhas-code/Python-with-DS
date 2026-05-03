def spiral(matrix):
    res = []

    if not matrix:
        return res

    top, bottom = 0, len(matrix) - 1
    left, right = 0, len(matrix[0]) - 1

    while top <= bottom and left <= right:

        # Left → Right
        for i in range(left, right + 1):
            res.append(matrix[top][i])
        top += 1

        # Top → Bottom
        for i in range(top, bottom + 1):
            res.append(matrix[i][right])
        right -= 1

        # Right → Left
        if top <= bottom:
            for i in range(right, left - 1, -1):
                res.append(matrix[bottom][i])
            bottom -= 1

        # Bottom → Top
        if left <= right:
            for i in range(bottom, top - 1, -1):
                res.append(matrix[i][left])
            left += 1

    return res
mat = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

print(spiral(mat))