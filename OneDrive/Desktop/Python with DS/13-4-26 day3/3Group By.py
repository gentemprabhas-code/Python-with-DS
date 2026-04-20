data = [
    ('Math', 'Bobby'),
    ('Science', 'Bablu'),
    ('Math', 'Pinkie'),
    ('Math', 'Ram'),
    ('Science', 'Chintu')
]

grouped = {}

for course, student in data:
    if course not in grouped:
        grouped[course] = set()
    grouped[course].add(student)

print(grouped)