from AlgorithmAnalysis import calculateTime
 
@calculateTime
def funAppendList(lst, num):
    for i in range(num):
        lst.append(i + 100)
 
if __name__ == '__main__':
    lst = []
    funAppendList(lst, 1000)
    print(lst)