class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.left = None
        self.right = None


class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        if self.root is None:
            self.root = Node(key, val)
            return
        prev = node = self.root
        while node:
            if key > node.key:
                prev = node
                node = node.right
            elif key < node.key:
                prev = node
                node = node.left
            else:
                node.val = val
                return
        nn = Node(key, val)
        if prev.key > key:
            prev.left = nn
        else:  # prev.key < key; prev.key won't = key
            prev.right = nn

    def get(self, key: int) -> int:
        node = self.root
        while node:
            if key < node.key:
                node = node.left
            elif key > node.key:
                node = node.right
            else:
                return node.val
        return -1

    def findMin(self, node):
        while node and node.left:
            node = node.left
        return node

    def getMin(self) -> int:
        res = self.findMin(self.root)
        return res.val if res else -1

    def findMax(self, node):
        while node and node.right:
            node = node.right
        return node

    def getMax(self) -> int:
        res = self.findMax(self.root)
        return res.val if res else -1

    def _remove(self, node, key):
        if node is None:
            return None  # None node
        if key > node.key:
            node.right = self._remove(node.right, key)
        elif key < node.key:
            node.left = self._remove(node.left, key)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            else:
                min_bigger = self.findMin(node.right)
                node.key = min_bigger.key
                node.val = min_bigger.val
                node.right = self._remove(node.right, min_bigger.key)
        return node

    def remove(self, key: int) -> None:
        self.root = self._remove(self.root, key)

    def traverse_key(self, node, res):
        if node is not None:
            self.traverse_key(node.left, res)
            res.append(node.key)
            self.traverse_key(node.right, res)

    def getInorderKeys(self) -> List[int]:
        res = []
        self.traverse_key(self.root, res)
        return res