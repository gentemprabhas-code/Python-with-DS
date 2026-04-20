
#inside usingModOne.py
#method #1
import funarg

if __name__ == '__main__':
    funarg.funOne()
    print(funarg.lstOne)
    print(funarg.lstTwo)
    funarg.funTwo()
 
#method #2
import funarg as fu

if __name__ == '__main__':
    fu.funOne()
    print(fu.lstOne)
    print(fu.lstTwo)
    fu.funTwo()

#method #3

if __name__ == '__main__':
    from funarg import lstOne, funOne, funTwo
    print(lstOne)
    funOne()
    funTwo()
 