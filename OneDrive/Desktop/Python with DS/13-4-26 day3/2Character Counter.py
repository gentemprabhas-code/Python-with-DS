sentence = 'This is just a lenghty string. This is a test string'

char_count = {}

for ch in sentence:
    if ch != ' ':   # ignore spaces
        if ch in char_count:
            char_count[ch] += 1
        else:
            char_count[ch] = 1

print(char_count)