class Node:
    def __init__(self, data):
        self.data, self.next, self.prev = data, None, None
   
    def __str__(self):
        return f'data: {self.data} Prev: {self.prev} Next: {self.next}'
 
class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None
 
    def insertBegining(self, data):
        newNode = Node(data)
 
        if self.head:
            self.head.prev = newNode
            newNode.next = self.head
        else:
            self.tail = newNode
       
        self.head = newNode
    def insertEnd(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
 
        self. Tail = newNode
       
    def insertEnd(self, data):
        pass
 
    def insertPos(self, pos, data):
        pass
 
    def deleteData(self, data):
        pass
 
    def dispForward(self):
        print(f'Forward Print: ',end='')
        temp = self.head
        while temp:
            print(f'{temp.data}', end='-->')
            temp = temp.next
        print('None')      
 
    def dispReverse(self):
        print(f'Reverse Print: ',end='')
        temp = self.tail
        while temp:
            print(f'{temp.data}', end='-->')
            temp = temp.prev
        print('None')
 
if __name__ == '__main__':
    lstOne = LinkedList()
    for i in range(10):
        lstOne.insertBegining(100 + i)
   
    lstOne.dispForward()
    lstOne.dispReverse()
 