class Node:
    def __init__(self, value):
        self.data, self.next = value, None

    def __str__(self):
        return f'{self.data}'


class CircularSingleLL:
    def __init__(self):
        self.head, self.tail = None, None

    # Insert at Beginning
    def insertBegining(self, value):
        newNode = Node(value)

        if self.head is None:
            self.head = self.tail = newNode
            newNode.next = newNode
            return

        newNode.next = self.head
        self.tail.next = newNode
        self.head = newNode

    # Insert at End
    def insertEnd(self, value):
        newNode = Node(value)

        if self.head is None:
            self.head = self.tail = newNode
            newNode.next = newNode
            return

        newNode.next = self.head
        self.tail.next = newNode
        self.tail = newNode

    # Insert at Position
    def insertPos(self, pos, value):

        if self.head is None:
            print("List is empty")
            return

        if pos == 0:
            self.insertBegining(value)
            return

        temp = self.head
        cnt = 1

        # Traverse to position
        while cnt < pos and temp.next != self.head:
            temp = temp.next
            cnt += 1

        # If position is beyond list
        if cnt < pos:
            print(f'pos {pos} Out of range')
            return

        newNode = Node(value)

        # Insert node
        newNode.next = temp.next
        temp.next = newNode

        # If inserted at end → update tail
        if temp == self.tail:
            self.tail = newNode

    # Display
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


# Driver code
if __name__ == '__main__':
    lst = CircularSingleLL()

    # Insert at beginning
    for i in range(3):
        lst.insertBegining(100 + i)

    # Insert at end
    for i in range(2):
        lst.insertEnd(200 + i)

    # Insert at position
    lst.insertPos(2, 999)

    lst.disp()