import sys
sys.path.append('C:/Users/prabhas yadav g/OneDrive/Desktop/wipro python')

from day4 import (
    isEven, isPrime, isPalindrome, isArmstrong, isFactorial, isLeap,
    bitState, bitToggle, nibbleToggle, leftRotate, rightRotate
)

if __name__ == '__main__':
    print(isEven(10))          # True
    print(isPrime(7))          # True
    print(isPalindrome(121))   # True
    print(isArmstrong(153))    # True
    print(isFactorial(120))    # True
    print(isLeap(2024))        # True

    print(bitState(10, 1))     # check bit
    print(bitToggle(10, 1))    # toggle bit
    print(nibbleToggle(10, 1)) # toggle 4 bits
    print(leftRotate(10, 2))   # rotate left
    print(rightRotate(10, 2))  # rotate right