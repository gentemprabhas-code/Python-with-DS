import sys

args = sys.argv

# Case 1: Only 'cat' → keyboard input
if len(args) == 1:
    print("Enter text (Ctrl+D to stop):")
    for line in sys.stdin:
        print(line, end='')

# Case 2: cat filename
elif len(args) == 2:
    filename = args[1]
    try:
        with open(filename, 'r') as f:
            for line in f:
                print(line, end='')
    except FileNotFoundError:
        print("File not found!")

# Case 3: cat -n filename
elif len(args) == 3 and args[1] == "-n":
    filename = args[2]
    try:
        with open(filename, 'r') as f:
            for i, line in enumerate(f, start=1):
                print(f"{i} {line}", end='')
    except FileNotFoundError:
        print("File not found!")