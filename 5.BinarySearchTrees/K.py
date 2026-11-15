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

    def next(self, key):
        curr = self.root
        ge = -1
        while curr is not None:
            if curr.data >= key:
                ge = curr.data
                curr = curr.left
            else:
                curr = curr.right
        return ge


bst = BinSearchTree()
n = int(input())
flag = False
for i in range(n):
    line = input().split()
    cmd = line[0]
    num = int(line[1])
    if cmd == "+":
        if flag:
            num = (num + y) % 10**9
        bst.insert(num)
        flag = False
    else:
        y = bst.next(num)
        print(y)
        flag = True