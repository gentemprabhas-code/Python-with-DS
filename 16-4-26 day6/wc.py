import sys
print(sys.argv)

args = sys.argv

def count_file(file):
    lines = 0
    words = 0
    chars = 0

    try:
        with open(file, 'r') as f:
            for line in f:
                lines += 1
                words += len(line.split())
                chars += len(line)
        return lines, words, chars
    except FileNotFoundError:
        print(f"{file} not found!")
        return 0, 0, 0


# No argument → keyboard input
if len(args) == 1:
    print("Enter text (Ctrl+D to stop):")
    text = sys.stdin.read()
    print(len(text.splitlines()), len(text.split()), len(text))

# wc file
elif len(args) == 2:
    l, w, c = count_file(args[1])
    print(l, w, c, args[1])

# wc -l / -w / -c
elif len(args) == 3:
    option = args[1]
    file = args[2]
    l, w, c = count_file(file)

    if option == "-l":
        print(l, file)
    elif option == "-w":
        print(w, file)
    elif option == "-c":
        print(c, file)