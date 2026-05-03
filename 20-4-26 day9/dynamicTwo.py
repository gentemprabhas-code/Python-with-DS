'''
    Dynamic Array Implementation (like Python list)
    Features:
    - append()
    - insert(pos, value)
    - indexing []
    - automatic resizing
'''

import ctypes

class DynamicArray:
    def __init__(self):
        self._size = 0
        self._capacity = 1
        self._Array = self._makeArray(self._capacity)

    def __len__(self):
        return self._size

    def capacity(self):
        return self._capacity

    def __getitem__(self, index):
        if not 0 <= index < self._size:
            raise IndexError(f'Invalid Index: {index}')
        return self._Array[index]

    def append(self, value):
        if self._size == self._capacity:
            print(f"Resizing from {self._capacity} to {2 * self._capacity}")
            self._resize(2 * self._capacity)

        self._Array[self._size] = value
        self._size += 1

    def insert(self, pos, value):
        # ✅ Validate position
        if not 0 <= pos <= self._size:
            raise IndexError(f'Invalid Index: {pos}')

        # ✅ Resize if needed
        if self._size == self._capacity:
            print(f"Resizing from {self._capacity} to {2 * self._capacity}")
            self._resize(2 * self._capacity)

        # ✅ Shift elements right
        for i in range(self._size, pos, -1):
            self._Array[i] = self._Array[i - 1]

        # ✅ Insert value
        self._Array[pos] = value
        self._size += 1

    def _resize(self, new_cap):
        new_array = self._makeArray(new_cap)
        for i in range(self._size):
            new_array[i] = self._Array[i]

        self._Array = new_array
        self._capacity = new_cap

    def _makeArray(self, cap):
        return (cap * ctypes.py_object)()

    def __str__(self):
        return "[" + ", ".join(str(self._Array[i]) for i in range(self._size)) + "]"


# 🔹 Testing
if __name__ == "__main__":
    arr = DynamicArray()

    print("Appending elements...")
    for i in range(5):
        arr.append(i + 1)
        print(arr, " | size:", len(arr), "capacity:", arr.capacity())

    print("\nInsert at beginning:")
    arr.insert(0, 99)
    print(arr)

    print("\nInsert in middle:")
    arr.insert(3, 55)
    print(arr)

    print("\nInsert at end:")
    arr.insert(len(arr), 77)
    print(arr)

    print("\nAccess index 2:", arr[2])