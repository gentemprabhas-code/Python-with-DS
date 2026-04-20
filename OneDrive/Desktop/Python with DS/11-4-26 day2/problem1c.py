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

# Fill list
for i in range(100):
    numbers.append(first + i)

# Convert non-primes to 0
for i in range(len(numbers)):
    if not is_prime(numbers[i]):
        numbers[i] = 0

# Find max consecutive zeros between primes
max_count = 0
current_count = 0
found_first_prime = False

for num in numbers:
    if num != 0:  # prime number
        if found_first_prime:
            max_count = max(max_count, current_count)
        found_first_prime = True
        current_count = 0
    else:
        if found_first_prime:
            current_count += 1

print("Max consecutive zeroes between two primes:", max_count)