import sys

# Check arguments count
if len(sys.argv) != 4:
    print("Usage: python exprt.py <num1> <operator> <num2>")
else:
    num1 = int(sys.argv[1])
    op = sys.argv[2]
    num2 = int(sys.argv[3])

    if op == '+':
        print(num1 + num2)

    elif op == '-':
        print(num1 - num2)

    elif op == '*':
        print(num1 * num2)

    elif op == '/':
        print(num1 / num2)

    elif op == '//':
        print(num1 // num2)

    elif op == '%':
        print(num1 % num2)

    else:
        print("Invalid operator")
#python one.py 10 // 20,python one.py 10 // 20,python one.py 10 % 20