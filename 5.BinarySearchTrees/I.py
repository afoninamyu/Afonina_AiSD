class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinSearchTree:
    def __init__(self):
        self.root = None
        self.balanced = True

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

    def order_up(self):
        self.balanced = True
        self._order_up(self.root)
        if self.balanced:
            return "YES"
        return "NO"

    def _order_up(self, node):
        if node is None:
            return 0
        lh = self._order_up(node.left)
        rh = self._order_up(node.right)
        if abs(lh - rh) > 1:
            self.balanced = False
        return max(lh, rh) + 1


bst = BinSearchTree()
a = input().split()
for x in a:
    if x == "0":
        break
    bst.insert(int(x))
print(bst.order_up())