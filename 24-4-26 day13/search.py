class Node:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None
   
    def __str__(self):
        return f'{self.data}'
 

class BSTree:
    def __init__(self):
        self.root = None
 

    # Insert (Iterative)
    def Insert(self, data):
        newNode = Node(data)
        if self.root is None:
            self.root = newNode
            return
       
        prev, curr = None, self.root
        while curr:
            prev = curr
            if data < curr.data:
                curr = curr.left
            else:
                curr = curr.right
       
        if data < prev.data:
            prev.left = newNode
        else:
            prev.right = newNode        
 

    # 🔍 Search (Iterative)
    def search(self, data):
        curr = self.root
        
        while curr:
            if curr.data == data:
                print(f"{data} Found")
                return curr
            elif data < curr.data:
                curr = curr.left
            else:
                curr = curr.right
        
        print(f"{data} Not Found")
        return None
 

    # Delete
    def remove(self, data):        
        pCurr, curr = None, self.root
        while curr and curr.data != data:
            pCurr = curr
            if data < curr.data:
                curr = curr.left
            else:
                curr = curr.right
 
        if curr is None:
            print(f'{data} Not Found')
            return
        
        elif curr.left is None:
            temp = curr.right
        elif curr.right is None:
            temp = curr.left
        else:
            pSucc, succ = None, curr.right
            while succ.left:
                pSucc = succ
                succ = succ.left
           
            if pSucc is None:
                succ.left = curr.left
            else:
                pSucc.left = succ.right
                succ.left = curr.left
                succ.right = curr.right
 
            temp = succ
       
        if pCurr is None:
            self.root = temp
        elif pCurr.left == curr:
            pCurr.left = temp
        else:
            pCurr.right = temp
 

    # Display
    def dispBST(self):
        print('Printing BST')
        print(f'Pre-Order: ', end='')
        self.preOrder(self.root)
        print()
 

    def preOrder(self, root):
        if root:
            print(root, end='  ')
            self.preOrder(root.left)
            self.preOrder(root.right)
 

# Main
if __name__ == '__main__':
    data = [50, 30, 80, 10, 20, 60, 100, 54, 58, 52, 70, 65, 78, 5, 15, 25]
    bst = BSTree()
    
    for value in data:
        bst.Insert(value)
 
    bst.dispBST()
    
    # 🔍 Search calls
    bst.search(60)
    bst.search(78)
    bst.search(999)  # Not present
    
    # Delete
    bst.remove(78)
    bst.remove(30)
    bst.remove(50)
    
    bst.dispBST()