rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

matrix = []
print("Enter elements:")

for i in range(rows):
    row = list(map(int, input().split()))
    matrix.append(row)

print("\nSpiral Order:")

top, bottom = 0, rows - 1
left, right = 0, cols - 1

while top <= bottom and left <= right:

    # left → right
    for i in range(left, right + 1):
        print(matrix[top][i], end=" ")
    top += 1

    # top → bottom
    for i in range(top, bottom + 1):
        print(matrix[i][right], end=" ")
    right -= 1

    if top <= bottom:
        # right → left
        for i in range(right, left - 1, -1):
            print(matrix[bottom][i], end=" ")
        bottom -= 1

    if left <= right:
        # bottom → top
        for i in range(bottom, top - 1, -1):
            print(matrix[i][left], end=" ")
        left += 1