def convert(strInput, base):
    res = 0

    # dictionary for digits
    digits_map = {
        '0':0, '1':1, '2':2, '3':3, '4':4,
        '5':5, '6':6, '7':7, '8':8, '9':9,
        'a':10, 'b':11, 'c':12, 'd':13, 'e':14, 'f':15,
        'A':10, 'B':11, 'C':12, 'D':13, 'E':14, 'F':15
    }

    for digit in strInput:
        # check valid character
        if digit not in digits_map:
            raise ValueError(f"Invalid character: {digit}")

        val = digits_map[digit]

        # check valid for base
        if val >= base:
            raise ValueError(f"Invalid digit '{digit}' for base {base}")

        res = res * base + val

    return res
# Decimal
print(convert('1234', 10))   # 1234

# Octal
print(convert('123', 8))     # 83

# Hexadecimal
print(convert('123abc', 16)) # 1194684