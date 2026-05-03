def quickSort(lst):
    if len(lst) <= 1:
        return lst
    pivot = lst[len(lst) // 2]
    left = [x for x in lst if x < pivot]
    middle = [x for x in lst if x == pivot]
    right = [x for x in lst if x > pivot]
 
    return quickSort(left) + middle + quickSort(right)
 
 
if __name__ == '__main__':
    from random import randint
    numValues = 10
    lstOne = [randint(1, 1000) for _ in range(numValues)]
    print(f'lst: {lstOne}')
    newList = quickSort(lstOne)
    print(f'lst: {lstOne}')
    print(f'newList: {newList}')
 