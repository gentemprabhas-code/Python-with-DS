# Create empty list
numbers = []

# Accept first element
first = int(input("Enter the first element: "))

# Add first element
numbers.append(first)

# Add next 99 elements
for i in range(1, 100):
    numbers.append(first + i)

# Print result
print(numbers)
