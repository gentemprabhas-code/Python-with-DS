def isLeap(year):
    if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
        return True
    return False


def monthName(m):
    months = ["January", "February", "March", "April", "May", "June",
              "July", "August", "September", "October", "November", "December"]
    return months[m - 1]


def maxDays(month, year):
    if month in [1, 3, 5, 7, 8, 10, 12]:
        return 31
    elif month in [4, 6, 9, 11]:
        return 30
    elif month == 2:
        return 29 if isLeap(year) else 28


def dayOfWeek(d, m, y):
    if m < 3:
        m += 12
        y -= 1

    k = y % 100
    j = y // 100

    f = d + ((13 * (m + 1)) // 5) + k + (k // 4) + (j // 4) + (5 * j)
    day = f % 7

    return (day + 6) % 7


def printCalendar(m, y):
    print(f"\n  {monthName(m)} {y}")
    print("Su Mo Tu We Th Fr Sa")

    start_day = dayOfWeek(1, m, y)
    days = maxDays(m, y)

    # spaces
    for _ in range(start_day):
        print("   ", end="")

    for day in range(1, days + 1):
        print(f"{day:2}", end=" ")

        if (start_day + day) % 7 == 0:
            print()

    print()


# 🔹 Take input from user
month = int(input("Enter month (1-12): "))
year = int(input("Enter year: "))

printCalendar(month, year)