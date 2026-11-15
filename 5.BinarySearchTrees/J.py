class Node:
    def __init__(self, data):
        self.data = data
        self.cnt = 1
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
                    curr.cnt += 1
                    break

    def order_up(self):
        res = []
        self._order_up(self.root, res)
        return res

    def _order_up(self, node, res):
        if node is None:
            return
        self._order_up(node.left, res)
        res.append(f"{node.data} {node.cnt}")
        self._order_up(node.right, res)


bst = BinSearchTree()
a = input().split()
for x in a:
    if x == "0":
        break
    bst.insert(int(x))
print(*bst.order_up())