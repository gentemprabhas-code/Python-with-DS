#factorial
def factorial(n):
    if n == 0 or n == 1:   # base case
        return 1
    return n * factorial(n - 1)  # recursive call

# Example
print(factorial(5))   # Output: 120


#Sum of Numbers from 0 to n
def sum_n(n):
    if n == 0:   # base case
        return 0
    return n + sum_n(n - 1)

# Example
print(sum_n(5))   # Output: 15


#Reverse a String
def reverse_string(s):
    if len(s) == 0:   # base case
        return s
    return s[-1] + reverse_string(s[:-1])

# Example
print(reverse_string("hello"))   # Output: olleh


#reverselist
def reverse_list(lst):
    if len(lst) == 0:   # base case
        return lst
    return [lst[-1]] + reverse_list(lst[:-1])

# Example
print(reverse_list([1, 2, 3, 4]))   # Output: [4, 3, 2, 1]


#Reverse number
def reverse_number(n, rev=0):
    if n == 0:   # base case
        return rev
    return reverse_number(n // 10, rev * 10 + n % 10)

# Example
print(reverse_number(1234))   # Output: 4321