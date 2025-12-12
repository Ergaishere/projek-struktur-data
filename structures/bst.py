class BSTNode:
    def __init__(self, key, motor):
        self.key = key
        self.motor = motor
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    def insert(self, key, motor):
        self.root = self._insert(self.root, key, motor)

    def _insert(self, node, key, motor):
        if node is None:
            return BSTNode(key, motor)
        if key < node.key:
            node.left = self._insert(node.left, key, motor)
        elif key > node.key:
            node.right = self._insert(node.right, key, motor)
        return node

    def search(self, key):
        return self._search(self.root, key)

    def _search(self, node, key):
        if node is None:
            return None
        if key == node.key:
            return node.motor
        if key < node.key:
            return self._search(node.left, key)
        return self._search(node.right, key)

    def delete(self, key):
        self.root = self._delete(self.root, key)

    def _delete(self, node, key):
        if node is None:
            return None

        if key < node.key:
            node.left = self._delete(node.left, key)
        elif key > node.key:
            node.right = self._delete(node.right, key)
        else:
            if node.left is None:
                return node.right
            if node.right is None:
                return node.left

            successor = self._min_value_node(node.right)
            node.key = successor.key
            node.motor = successor.motor
            node.right = self._delete(node.right, successor.key)

        return node

    def _min_value_node(self, node):
        current = node
        while current.left:
            current = current.left
        return current

    def inorder(self):
        result = []
        self._inorder(self.root, result)
        return result

    def _inorder(self, node, result):
        if node:
            self._inorder(node.left, result)
            result.append(node.motor)
            self._inorder(node.right, result)