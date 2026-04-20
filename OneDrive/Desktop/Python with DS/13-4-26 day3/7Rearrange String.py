from collections import Counter
import heapq

s = input("Enter string: ")

freq = Counter(s)

# Max heap (negative frequency)
heap = [(-count, char) for char, count in freq.items()]
heapq.heapify(heap)

prev = (0, '')
result = ""

while heap:
    count, char = heapq.heappop(heap)
    result += char

    # Add previous back if still remaining
    if prev[0] < 0:
        heapq.heappush(heap, prev)

    # Decrease count
    count += 1
    prev = (count, char)

# Check valid result
if len(result) != len(s):
    print("Output: ''")
else:
    print("Output:", result)