num = 10   # 00001010
pos = 1

print("Before:", num, "->", format(num, '08b'))

if pos == 1:
    mask = 0b00001111   # lower nibble
elif pos == 4:
    mask = 0b11110000   # upper nibble
else:
    print("Invalid position")
    exit()

# Toggle nibble
result = num ^ mask

print("After :", result, "->", format(result, '08b'))