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

    def s_max(self):
        curr = self.root
        prev = None
        while curr.right is not None:
            prev = curr
            curr = curr.right
        if curr.left is not None:
            return self._max_node(curr.left)
        return prev.data

    def _max_node(self, node):
        curr = node
        while curr.right is not None:
            curr = curr.right
        return curr.data


bst = BinSearchTree()
a = input().split()
for x in a:
    if x == "0":
        break
    bst.insert(int(x))
print(bst.s_max())