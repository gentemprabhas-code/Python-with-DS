class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
   
    def __str__(self):
        return f'data: {self.data} Next: {self.next}'


class LinkedList:
    def __init__(self):
        self.head = None

    # Insert at Beginning
    def insertBegining(self, data):
        newNode = Node(data)
        newNode.next = self.head
        self.head = newNode

    # Insert at End
    def insertEnd(self, data):
        newNode = Node(data)
        if self.head is None:
            self.head = newNode
            return
        
        temp = self.head
        while temp.next:
            temp = temp.next
        temp.next = newNode

    # Insert at Position (your logic improved)
    def insertPos(self, pos, data):
        newNode = Node(data)

        # Case 1: Insert at beginning
        if pos == 1:
            newNode.next = self.head
            self.head = newNode
            return

        temp = self.head
        cnt = 1

        # Traverse to (pos-1)
        while temp is not None and cnt < pos - 1:
            temp = temp.next
            cnt += 1

        # If position is invalid
        if temp is None:
            print("Position out of range")
            return

        # Insert node
        newNode.next = temp.next
        temp.next = newNode

    # Delete by Value
    def deleteData(self, data):
        temp = self.head

        # Case 1: Delete head
        if temp and temp.data == data:
            self.head = temp.next
            return

        prev = None
        while temp and temp.data != data:
            prev = temp
            temp = temp.next

        # If data not found
        if temp is None:
            print("Value not found")
            return

        prev.next = temp.next

    # Display Linked List
    def disp(self):
        tempNode = self.head
        print('Linked List: ', end='')
        while tempNode:
            print(tempNode.data, end=' --> ')
            tempNode = tempNode.next
        print('None')


# Driver Code
if __name__ == '__main__':
    lstOne = LinkedList()

    # Insert at Beginning
    for i in range(5):
        lstOne.insertBegining(100 + i)
    lstOne.disp()

    # Insert at End
    for i in range(5):
        lstOne.insertEnd(200 + i)
    lstOne.disp()

    # Insert at Position
    lstOne.insertPos(3, 999)
    lstOne.disp()

    # Delete a Value
    lstOne.deleteData(102)
    lstOne.disp()