from .node import Node


class BST:
    def __init__(self):
        self.root = None  # empty tree

    def insert(self, data):
        new_node = Node(data)
        # empty tree, the new node becomes the root
        if self.root is None:
            self.root = new_node
            return
        # otherwise walk down until we find an empty spot for it
        current = self.root
        while True:
            # duplicates go to the right subtree
            if data < current.data:
                if current.left is None:
                    current.left = new_node
                    return
                current = current.left
            else:
                if current.right is None:
                    current.right = new_node
                    return
                current = current.right

    def contains(self, data):
        # same walk as insert: smaller goes left, bigger goes right
        current = self.root
        while current is not None:
            if data == current.data:
                return True
            current = current.left if data < current.data else current.right
        return False  # fell off the tree, so it isn't in there

    def in_order(self):
        # in-order (left, node, right) on a BST gives the values sorted,
        # we rely on this in the transformer
        result = []
        self._in_order(self.root, result)
        return result

    def _in_order(self, node, result):
        if node is None:
            return  # base case
        self._in_order(node.left, result)
        result.append(node.data)
        self._in_order(node.right, result)
