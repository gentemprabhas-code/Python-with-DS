sentence = 'This is just a lenghty string. This is a test string'

words = sentence.split()
word_count = {}

for word in words:
    word = word.lower().strip('.,')  # remove punctuation and make lowercase
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

print(word_count)