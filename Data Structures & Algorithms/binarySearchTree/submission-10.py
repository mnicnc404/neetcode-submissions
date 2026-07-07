class Node:
    def __init__(self, key, val):
        self.key = key
        self.val = val
        self.left = None  # smaller
        self.right = None  # bigger

class TreeMap:
    
    def __init__(self):
        self.root = None

    def insert(self, key: int, val: int) -> None:
        if self.root is None:
            self.root = Node(key, val)
            return
        prev = cur = self.root
        while cur:
            prev = cur
            if key > cur.key:
                cur = cur.right
            elif key < cur.key:
                cur = cur.left
            else:
                cur.val = val
                return
        node = Node(key, val)
        if key > prev.key:
            prev.right = node
        else:  # 0% chance prev.key == key
            prev.left = node

    def get(self, key: int) -> int:
        cur = self.root
        while cur:
            if key > cur.key:
                cur = cur.right
            elif key < cur.key:
                cur = cur.left
            else:
                return cur.val
        return -1

    def getMin(self) -> int:
        node = self.root
        while node and node.left is not None:
            node = node.left
        return node.val if node is not None else -1

    def getMax(self) -> int:
        node = self.root
        while node and node.right is not None:
            node = node.right
        return node.val if node is not None else -1

    def _remove(self, key: int, node: Node):
        if node is None:
            return None
        if key > node.key:
            node.right = self._remove(key, node.right)
        elif key < node.key:
            node.left = self._remove(key, node.left)
        else:
            if node.left is None:
                return node.right
            elif node.right is None:
                return node.left
            lefty = node.left
            while lefty.right:
                lefty = lefty.right
            node.key = lefty.key
            node.val = lefty.val
            node.left = self._remove(lefty.key, node.left)
        return node

    def remove(self, key: int) -> None:
        # better have a _remove that returns a node
        # so that the parent node can concat to the
        # node that is moved up
        self.root = self._remove(key, self.root)

    def traverse(self, node, res):
        if node is not None:
            self.traverse(node.left, res)
            res.append(node.key)
            self.traverse(node.right, res)

    def getInorderKeys(self) -> List[int]:
        res = []
        self.traverse(self.root, res)
        return res