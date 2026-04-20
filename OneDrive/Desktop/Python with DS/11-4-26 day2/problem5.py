rows = int(input("Enter rows: "))
cols = int(input("Enter cols: "))

matrix = []

for i in range(rows):
    row = []
    for j in range(cols):
        row.append(0)
    matrix.append(row)

print("\nZero Matrix:")
for r in matrix:
    print(r)