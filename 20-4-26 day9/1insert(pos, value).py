'''
    Implementing Dynamic Array with insert method
'''

import ctypes

class DynamicArray:
    def __init__(self):  # constructor
        self._size = 0
        self._capacity = 1
        self._Array = self._makeArray(self._capacity)

    def __len__(self):  # len()
        return self._size

    def capacity(self):
        return self._capacity

    def __getitem__(self, key):  # [] operator
        if not 0 <= key < self._size:
            raise IndexError(f'Invalid Index: {key}')
        return self._Array[key]

    def append(self, value):
        if self._size == self._capacity:
            print(f'Resizing... {self._size}')
            self._resize(2 * self._capacity)
        self._Array[self._size] = value
        self._size += 1

    # 🔹 INSERT METHOD
    def insert(self, pos, value):
        if not 0 <= pos <= self._size:
            raise IndexError(f'Invalid Index: {pos}')

        if self._size == self._capacity:
            print(f'Resizing... {self._size}')
            self._resize(2 * self._capacity)

        # shift elements to right
        for i in range(self._size, pos, -1):
            self._Array[i] = self._Array[i - 1]

        self._Array[pos] = value
        self._size += 1

    def _resize(self, cap):
        tempArray = self._makeArray(cap)
        for i in range(self._size):
            tempArray[i] = self._Array[i]
        self._Array = tempArray
        self._capacity = cap

    def _makeArray(self, cap):
        return (cap * ctypes.py_object)()

    # Optional: for easy printing
    def __str__(self):
        return "[" + ", ".join(str(self._Array[i]) for i in range(self._size)) + "]"


# 🔹 MAIN TEST
if __name__ == '__main__':
    arrOne = DynamicArray()

    # Append values
    for i in range(5):
        arrOne.append(i + 1)

    print("Array after append:", arrOne)
    print("Length:", len(arrOne), "Capacity:", arrOne.capacity())

    # Insert value
    arrOne.insert(2, 99)

    print("After insert at position 2:", arrOne)
    print("Length:", len(arrOne), "Capacity:", arrOne.capacity())