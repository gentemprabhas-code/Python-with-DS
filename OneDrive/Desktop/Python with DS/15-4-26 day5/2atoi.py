def convert(s):
    try:
        s = s.strip()

        if len(s) == 0:
            raise ValueError("Empty string is not allowed")

        sign = 1
        i = 0
        num = 0

        if s[0] == '-':
            sign = -1
            i += 1
        elif s[0] == '+':
            i += 1

        while i < len(s):
            if not s[i].isdigit():
                raise ValueError(f"Invalid literal: {s[i]}")
            num = num * 10 + (ord(s[i]) - ord('0'))
            i += 1

        return sign * num

    except ValueError as e:
        print("Error:", e)

    finally:
        print("Done")


#CALL FUNCTION (THIS WAS MISSING)
print(convert("123"))
print(convert("-45"))
print(convert("12a3"))
print(convert(""))