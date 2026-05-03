# Function to check prime
def is_prime(n):
    if n < 2:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
    return True

# Create list
numbers = []
first = int(input("Enter the first element: "))

# Fill list with 100 elements
for i in range(100):
    numbers.append(first + i)

# Modify list (prime or 0)
for i in range(len(numbers)):
    if not is_prime(numbers[i]):
        numbers[i] = 0

# Print output
print(*numbers, sep=", ")