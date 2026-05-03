# ---------------- AVL TREE ----------------
class AVLNode:
    def __init__(self, data):
        self.data = data
        self.left = self.right = None
        self.height = 1

class AVLTree:
    def __init__(self):
        self.root = None

    def height(self, node):
        return node.height if node else 0

    def balance(self, node):
        return self.height(node.left) - self.height(node.right)

    def rightRotate(self, y):
        x = y.left
        t2 = x.right

        x.right = y
        y.left = t2

        y.height = 1 + max(self.height(y.left), self.height(y.right))
        x.height = 1 + max(self.height(x.left), self.height(x.right))

        return x

    def leftRotate(self, x):
        y = x.right
        t2 = y.left

        y.left = x
        x.right = t2

        x.height = 1 + max(self.height(x.left), self.height(x.right))
        y.height = 1 + max(self.height(y.left), self.height(y.right))

        return y

    def insert(self, root, key):
        if not root:
            return AVLNode(key)

        if key < root.data:
            root.left = self.insert(root.left, key)
        else:
            root.right = self.insert(root.right, key)

        root.height = 1 + max(self.height(root.left), self.height(root.right))
        bf = self.balance(root)

        # Rotations
        if bf > 1 and key < root.left.data:
            return self.rightRotate(root)

        if bf < -1 and key > root.right.data:
            return self.leftRotate(root)

        if bf > 1 and key > root.left.data:
            root.left = self.leftRotate(root.left)
            return self.rightRotate(root)

        if bf < -1 and key < root.right.data:
            root.right = self.rightRotate(root.right)
            return self.leftRotate(root)

        return root

    def inorder(self, root):
        if root:
            self.inorder(root.left)
            print(root.data, end=" ")
            self.inorder(root.right)


# ---------------- MIN HEAP ----------------
class MinHeap:
    def __init__(self):
        self.heap = []

    def insert(self, val):
        self.heap.append(val)
        self.heapify_up(len(self.heap) - 1)

    def heapify_up(self, i):
        parent = (i - 1) // 2
        if i > 0 and self.heap[i] < self.heap[parent]:
            self.heap[i], self.heap[parent] = self.heap[parent], self.heap[i]
            self.heapify_up(parent)

    def extract_min(self):
        if not self.heap:
            return None

        root = self.heap[0]
        self.heap[0] = self.heap[-1]
        self.heap.pop()
        self.heapify_down(0)
        return root

    def heapify_down(self, i):
        smallest = i
        l, r = 2*i + 1, 2*i + 2

        if l < len(self.heap) and self.heap[l] < self.heap[smallest]:
            smallest = l
        if r < len(self.heap) and self.heap[r] < self.heap[smallest]:
            smallest = r

        if smallest != i:
            self.heap[i], self.heap[smallest] = self.heap[smallest], self.heap[i]
            self.heapify_down(smallest)


# ---------------- TRIE ----------------
class TrieNode:
    def __init__(self):
        self.children = {}
        self.end = False

class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                curr.children[ch] = TrieNode()
            curr = curr.children[ch]
        curr.end = True

    def search(self, word):
        curr = self.root
        for ch in word:
            if ch not in curr.children:
                return False
            curr = curr.children[ch]
        return curr.end


# ---------------- MAIN ----------------
if __name__ == "__main__":

    # AVL
    print("AVL Tree Inorder:")
    avl = AVLTree()
    root = None
    for val in [10, 20, 30, 40, 50, 25]:
        root = avl.insert(root, val)
    avl.inorder(root)

    print("\n")

    # Heap
    print("Min Heap:")
    heap = MinHeap()
    for val in [5, 3, 8, 1, 2]:
        heap.insert(val)

    print("Extract Min:", heap.extract_min())
    print("Heap:", heap.heap)

    print("\n")

    # Trie
    print("Trie:")
    trie = Trie()
    trie.insert("hello")
    trie.insert("world")

    print("Search 'hello':", trie.search("hello"))
    print("Search 'hi':", trie.search("hi"))