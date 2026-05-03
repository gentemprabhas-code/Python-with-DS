import sys

args = sys.argv

# Check for -n option
line_number = False
files = []

if len(args) > 1 and args[1] == "-n":
    line_number = True
    files = args[2:]
else:
    files = args[1:]

# If no files → keyboard input
if not files:
    print("Enter text (Ctrl+D to stop):")
    for line in sys.stdin:
        print(line, end='')

# Read multiple files
else:
    count = 1
    for file in files:
        try:
            with open(file, 'r') as f:
                for line in f:
                    if line_number:
                        print(f"{count} {line}", end='')
                        count += 1
                    else:
                        print(line, end='')
        except FileNotFoundError:
            print(f"{file} not found!")