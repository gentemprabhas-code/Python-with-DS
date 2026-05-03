sentence = input("Enter sentence: ")

cleaned = ""

for ch in sentence:
    if ch.isalnum():              # Keep only letters and numbers
        cleaned += ch.lower()     # Convert to lowercase

if cleaned == cleaned[::-1]:
    print("Output: True")
else:
    print("Output: False")