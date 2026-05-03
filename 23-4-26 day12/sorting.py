 
def bubbleSort(lst):
    size = len(lst)
    for i in range(size):
        isSwapped = False
        for j in range(0, size - i - 1):
            if lst[j] > lst[j+1]:
                lst[j], lst[j+1] = lst[j+1], lst[j]
                isSwapped = True
        if not isSwapped:
            break
 
if __name__ == '__main__':
    from random import randint
    numValues = 10
    lstOne = [randint(1, 1000) for _ in range(numValues)]
    print(f'lst: {lstOne}')
    bubbleSort(lstOne)
    print(f'lst: {lstOne}')
 