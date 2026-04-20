num = int(input("Enter a number: "))

if num % 100 >= 11 and num % 100 <= 13:
    suffix = "th"
else:
    if num % 10 == 1:
        suffix = "st"
    else:
        if num % 10 == 2:
            suffix = "nd"
        else:
            if num % 10 == 3:
                suffix = "rd"
            else:
                suffix = "th"

print(str(num) + suffix)