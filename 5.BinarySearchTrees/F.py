class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinSearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self.root is None:
            self.root = Node(key)
        else:
            curr = self.root
            while True:
                if key < curr.data:
                    if curr.left is None:
                        curr.left = Node(key)
                        break
                    curr = curr.left
                elif key > curr.data:
                    if curr.right is None:
                        curr.right = Node(key)
                        break
                    curr = curr.right
                else:
                    break

    def leaves(self):
        return self._leaves(self.root)

    def _leaves(self, node):
        if node is None:
            return
        self._leaves(node.left)
        if node.left is None and node.right is None:
            print(node.data)
        self._leaves(node.right)


bst = BinSearchTree()
a = input().split()
for x in a:
    if x == "0":
        break
    bst.insert(int(x))
bst.leaves()