# numOps.py

# 1. Even check
def isEven(num):
    return num % 2 == 0


# 2. Prime check
def isPrime(num):
    if num <= 1:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True


# 3. Palindrome number
def isPalindrome(num):
    return str(num) == str(num)[::-1]


# 4. Armstrong number
def isArmstrong(num):
    digits = str(num)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    return total == num


# 5. Check if number is factorial of some number
def isFactorial(num):
    i = 1
    fact = 1

    while fact < num:
        i += 1
        fact *= i

    return fact == num


# 6. Leap year
def isLeap(year):
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)