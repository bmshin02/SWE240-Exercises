"""Binary Search Tree of student records, ordered by last name (case-insensitive).

Student-written. Sources used: (cite here as you go).
"""
from node import Node
from student import normalize_key
from collections import deque


class BST:
    def __init__(self):
        self.root = None

    def insert(self, student):
        """Add student. Return True if added, False if that last name exists."""

        new_node = Node(student)
        key = normalize_key(student.last_name)

        # Empty tree: the new node is the root.
        if self.root is None:
            self.root = new_node
            return True

        parent = None
        current = self.root
        while current is not None:
            current_key = current.data.key()
            if key == current_key:
                return False  # last name already in the tree, ignore it
            parent = current  # remember the last real node we stood on
            if key < current_key:
                current = current.left
            else:
                current = current.right

        # current is now None: we fell off the tree just below parent.
        if key < parent.data.key():
            parent.left = new_node
        else:
            parent.right = new_node
        return True

    def search(self, last_name):
        key = normalize_key(last_name) # what are trying to look for

        current = self.root

        while current is not None:
            current_key = current.data.key() # get the last name 
            if key == current_key:
                return current

            if key < current_key:
                current = current.left
            else:
                current = current.right

        # if we couldnt find the student then return none
        return None


    def delete(self, last_name):
        key = normalize_key(last_name)

        # Nothing to delete if the name isn't in the tree.
        if self.search(last_name) is None:
            return False

        self.root = self._delete_node(self.root, key)
        return True

    def _delete_node(self, node, key):

        if key < node.data.key():
            node.left = self._delete_node(node.left, key)
            return node
        if key > node.data.key():
            node.right = self._delete_node(node.right, key)
            return node
        
        if node.left is None:
            return node.right
        if node.right is None:
            return node.left

        predecessor = node.left
        while predecessor.right is not None:
            predecessor = predecessor.right
        node.data = predecessor.data
        node.left = self._delete_node(node.left, predecessor.data.key())
        return node

    def in_order_traversal(self):
        result = [] 
        self.in_order(self.root, result)
        return result

    def in_order(self, node, result):
        if node is None:
            return

        self.in_order(node.left, result)
        result.append(node)
        self.in_order(node.right, result)

    def pre_order_traversal(self):
        result = []
        self._pre_order(self.root, result)
        return result

    def _pre_order(self, node, result):
        if node is None:
            return

        result.append(node)  # visit the node before its subtrees
        self._pre_order(node.left, result)
        self._pre_order(node.right, result)

    def post_order_traversal(self):
    
        result = []
        self._post_order(self.root, result)
        return result

    def _post_order(self, node, result):
        if node is None:
            return

        self._post_order(node.left, result)
        self._post_order(node.right, result)
        result.append(node)  # visit the node after its subtrees

    def level_order_traversal(self):
        result = []

        if self.root is None:
            return result

        queue = deque([self.root])

        while queue:
            node = queue.popleft()
            result.append(node)

            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

        return result
