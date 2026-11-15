class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinSearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key):
        if self._search(self.root, key):
            return "ALREADY"
        self.root = self._insert(self.root, key)
        return "DONE"

    def _insert(self, node, key):
        if node is None:
            return Node(key)
        if key < node.data:
            node.left = self._insert(node.left, key)
        elif key > node.data:
            node.right = self._insert(node.right, key)
        return node

    def search(self, key):
        if self._search(self.root, key):
            return "YES"
        return "NO"

    def _search(self, node, key):
        if node is None:
            return False
        if node.data == key:
            return True
        if key < node.data:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def delete(self, key):
        if not self._search(self.root, key):
            return "CANNOT"
        self.root = self._delete(self.root, key)
        return "DONE"

    def _delete(self, node, key):
        if node is None:
            return node
        if key < node.data:
            node.left = self._delete(node.left, key)
        elif key > node.data:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            max_node = self._max_node(node.left)
            node.data = max_node.data
            node.left = self._delete(node.left, max_node.data)
        return node

    def find_max(self):
        if self.root is None:
            return f'{str(None)}'
        return self._max_node(self.root).data

    def _max_node(self, node):
        current = node
        while current.right is not None:
            current = current.right
        return current

    def print_tree(self):
        self._print_tree(self.root, 0)

    def _print_tree(self, node, level):
        if node is None:
            return
        self._print_tree(node.left, level + 1)
        print("." * level + str(node.data))
        self._print_tree(node.right, level + 1)


bst = BinSearchTree()

while True:
    try:
        line = input().split()
        cmd = line[0]

        if cmd == "ADD":
            print(bst.insert(int(line[1])))
        elif cmd == "DELETE":
            print(bst.delete(int(line[1])))
        elif cmd == "SEARCH":
            print(bst.search(int(line[1])))
        elif cmd == "PRINTTREE":
            bst.print_tree()
    except:
        break