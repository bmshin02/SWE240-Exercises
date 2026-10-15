"""Binary Search Tree of student records, ordered by last name (case-insensitive).

Student-written. Sources used: (cite here as you go).
"""
from node import Node
from student import normalize_key


class BST:
    def __init__(self):
        self.root = None

    def insert(self, student):
        """Add student. Return True if added, False if that last name exists."""
        raise NotImplementedError

    def search(self, last_name):
        """Return the Node whose last name matches (case-insensitive), else None."""
        raise NotImplementedError

    def delete(self, last_name):
        """Remove the matching node. Return True if removed, False if not found."""
        raise NotImplementedError

    def in_order_traversal(self):
        """Return list of Nodes, ascending by last name. Must be recursive."""
        raise NotImplementedError

    def pre_order_traversal(self):
        raise NotImplementedError

    def post_order_traversal(self):
        raise NotImplementedError

    def level_order_traversal(self):
        """Return list of Nodes level by level, left to right. Use a queue."""
        raise NotImplementedError
