def heapSort(lst):
    size = len(lst)
 
    for index in range(size // 2 - 1, -1, -1):#build max heap
        heapify(lst, size, index)
 
 
    for index in range(size - 1, 0, -1):
        lst[0], lst[index] = lst[index], lst[0]
        heapify(lst, index, 0)
 
    return lst
 
def heapify(lst, size, index):#max heap
    largest = index
    leftChild = 2 * index + 1
    rightChild = 2 * index + 2
 
    if leftChild < size and lst[leftChild] > lst[largest]:
        largest = leftChild
 
    if rightChild < size and lst[rightChild] > lst[largest]:
        largest = rightChild
 
    if largest != index:
        lst[index], lst[largest] = lst[largest], lst[index]
        heapify(lst, size, largest)      
 
 
if __name__ == '__main__':
    from random import randint
    numValues = 10
    lstOne = [randint(1, 1000) for _ in range(numValues)]
    print(f'lst: {lstOne}')
    heapSort(lstOne)
    print(f'lst: {lstOne}')
 