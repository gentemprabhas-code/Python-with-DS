sentence = input("Enter sentence: ")

words = sentence.split()       # Split into words
reversed_words = words[::-1]   # Reverse list

result = " ".join(reversed_words)  # Join back to string

print("Output:", result)