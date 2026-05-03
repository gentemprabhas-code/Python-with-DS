num = 10   
pos = 1

print("Before:", num, "->", bin(num))

# Toggle bit
num = num ^ (1 << pos)

print("After :", num, "->", bin(num))