a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

result = 0

print("first\tsecond\tresult")

while a > 0:
    print(a, "\t", b, "\t", result)
    
    if a % 2 != 0:   # if odd
        result += b
    
    a = a // 2
    b = b * 2

print("Final Result:", result)