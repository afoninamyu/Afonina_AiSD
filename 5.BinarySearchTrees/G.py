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

    def two_children(self):
        res = []
        self._two_children(self.root, res)
        return res

    def _two_children(self, node, res):
        if node is None:
            return
        self._two_children(node.left, res)
        if node.left is not None and node.right is not None:
            res.append(node.data)
        self._two_children(node.right, res)


bst = BinSearchTree()
a = input().split()
for x in a:
    if x == "0":
        break
    bst.insert(int(x))
print(*bst.two_children())