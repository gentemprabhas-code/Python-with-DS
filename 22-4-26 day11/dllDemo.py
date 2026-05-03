def insertPos(self, pos, data):

    newNode = Node(data) 

    print(f'pos: {pos} data: {data}')

    if self.head is None: #empty list

        self.head = self.tail = newNode

        return
 
    if pos == 0:

        self.head.prev = newNode

        newNode.next = self.head             

        self.head = newNode

    else:

        temp, cnt = self.head, 1        

        while temp and cnt < pos:#getting position

            cnt, temp = cnt + 1, temp.next
 
        if temp is None:

            print(f' Position {pos} out of index')

        else:

            newNode.next = temp.next 

            newNode.prev = temp
 
            if temp.next:

                temp.next.prev = newNode

                temp.next = newNode

            else:

                temp.next = newNode

                self.tail = newNode



