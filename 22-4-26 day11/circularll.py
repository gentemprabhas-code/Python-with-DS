class Node:
    def __init__(self, value):
        self.data, self.next = value, None
 
    def __str__(self):
        return f'{self.data}'
   
class CircularSigleLL:
    def __init__(self):
        self.head = None
 
    def insertBegining(self, value):
        newNode = Node(value)
 
        if self.head is None:
            self.head = newNode
            newNode.next = newNode
            return
 
        temp = self.head
        while temp.next != self.head: #finding out last node
            temp = temp.next
 
        newNode.next = self.head #existing head as second
        temp.next = newNode #last node storing first node address
        self.head = newNode #newNode as head node
 
    def disp(self):
        if self.head is None:
            print('Empty List')
            return
       
        temp = self.head
        while True:
            print(temp, end='-->')
            temp = temp.next
            if temp == self.head:
                break
 
        print('head')
 
if __name__ == '__main__':
    lstOne = CircularSigleLL()
    for i in range(5):
        lstOne.insertBegining(100 + i)
   
    lstOne.disp()