s = input("Enter string: ")

i = 0
n = len(s)

# Step 1: Skip whitespace
while i < n and s[i] == ' ':
    i += 1

# Step 2: Handle sign
sign = 1
if i < n and (s[i] == '+' or s[i] == '-'):
    if s[i] == '-':
        sign = -1
    i += 1

# Step 3: Convert digits
num = 0
while i < n and s[i].isdigit():
    num = num * 10 + int(s[i])
    i += 1

print("Output:", sign * num)