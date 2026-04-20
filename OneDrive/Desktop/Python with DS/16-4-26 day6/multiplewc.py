import sys

args = sys.argv
print("Arguments:", args)   # debug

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


if len(args) == 1:
    print("Enter text (Ctrl+Z + Enter to stop):")
    text = sys.stdin.read()
    print(len(text.splitlines()), len(text.split()), len(text))

else:
    total_lines = total_words = total_chars = 0

    for file in args[1:]:
        print(f"Reading: {file}")   # debug
        l, w, c = count_file(file)
        print(l, w, c, file)

        total_lines += l
        total_words += w
        total_chars += c

    if len(args) > 2:
        print(total_lines, total_words, total_chars, "total")