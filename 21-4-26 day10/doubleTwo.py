class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

    def __str__(self):
        return str(self.data)


class LinkedList:
    def __init__(self):
        self.head = None
        self.tail = None

    # Insert at beginning
    def insertBegining(self, data):
        newNode = Node(data)

        if self.head is None:
            self.head = self.tail = newNode
        else:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode

    # Insert at end
    def insertEnd(self, data):
        newNode = Node(data)

        if self.head is None:
            self.head = self.tail = newNode
        else:
            self.tail.next = newNode
            newNode.prev = self.tail
            self.tail = newNode

    # Insert at position
    def insertPos(self, pos, data):
        newNode = Node(data)
        print(f'pos: {pos} data: {data}')

        # empty list
        if self.head is None:
            if pos == 0:
                self.head = self.tail = newNode
            else:
                print("Position out of index (list is empty)")
            return

        # insert at beginning
        if pos == 0:
            newNode.next = self.head
            self.head.prev = newNode
            self.head = newNode
            return

        temp = self.head
        cnt = 0

        # move to position
        while temp and cnt < pos - 1:
            temp = temp.next
            cnt += 1

        if temp is None:
            print(f'Position {pos} out of index')
            return

        # insert in middle or end
        newNode.next = temp.next
        newNode.prev = temp

        if temp.next:
            temp.next.prev = newNode
        else:
            self.tail = newNode

        temp.next = newNode

    # Delete by value
    def deleteData(self, data):
        temp = self.head

        while temp:
            if temp.data == data:
                if temp == self.head:
                    self.head = temp.next
                    if self.head:
                        self.head.prev = None
                elif temp == self.tail:
                    self.tail = temp.prev
                    if self.tail:
                        self.tail.next = None
                else:
                    temp.prev.next = temp.next
                    temp.next.prev = temp.prev
                return
            temp = temp.next

    # Display forward
    def dispForward(self):
        temp = self.head
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.next
        print("None")

    # Display reverse
    def dispReverse(self):
        temp = self.tail
        while temp:
            print(temp.data, end=" <-> ")
            temp = temp.prev
        print("None")


# Test
if __name__ == '__main__':
    lstOne = LinkedList()

    lstOne.insertBegining(10)
    lstOne.insertBegining(20)
    lstOne.insertEnd(30)
    lstOne.insertPos(1, 25)

    print("Forward:")
    lstOne.dispForward()

    print("Reverse:")
    lstOne.dispReverse()

    lstOne.deleteData(25)

    print("After deletion:")
    lstOne.dispForward()