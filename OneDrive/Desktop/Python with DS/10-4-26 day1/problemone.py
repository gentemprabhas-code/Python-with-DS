d = 10
month = 3
year = 2026


offsets = {
    3: 2, 4: 5, 5: 7, 6: 10,
    7: 12, 8: 15, 9: 18, 10: 20,
    11: 23, 12: 25, 1: 28, 2: 31
}


if month == 1 or month == 2:
    year -= 1


c = year // 100
y = year % 100


w = (d + offsets[month] + y + (y // 4) + (c // 4) - 2 * c) % 7

print(w)