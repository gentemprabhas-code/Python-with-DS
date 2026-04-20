'''
    Dynamic Array Implementation
    Features:
    - append()
    - insert(pos, value)
    - remove(value)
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
            self._resize(2 * self._capacity)
        self._Array[self._size] = value
        self._size += 1

    def insert(self, pos, value):
        if not 0 <= pos <= self._size:
            raise IndexError(f'Invalid Index: {pos}')

        if self._size == self._capacity:
            self._resize(2 * self._capacity)

        for i in range(self._size, pos, -1):
            self._Array[i] = self._Array[i - 1]

        self._Array[pos] = value
        self._size += 1

    # 🔹 REMOVE METHOD (by value)
    def remove(self, value):
        # Step 1: find index of value
        for i in range(self._size):
            if self._Array[i] == value:
                
                # Step 2: shift elements left
                for j in range(i, self._size - 1):
                    self._Array[j] = self._Array[j + 1]
                
                # Step 3: clear last element
                self._Array[self._size - 1] = None
                
                # Step 4: reduce size
                self._size -= 1
                return
        
        # If value not found
        raise ValueError(f'{value} not found in array')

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


# 🔹 TESTING
if __name__ == "__main__":
    arr = DynamicArray()

    for i in range(1, 6):
        arr.append(i)

    print("Initial:", arr)

    arr.remove(3)
    print("After removing 3:", arr)

    arr.remove(1)
    print("After removing 1:", arr)

    # Uncomment to test error
    # arr.remove(100)