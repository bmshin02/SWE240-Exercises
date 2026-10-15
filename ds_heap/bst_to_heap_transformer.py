from collections import deque

from .heap_builder import HeapBuilder


class BSTToHeapTransformer:
    def __init__(self):
        # reuse the HeapBuilder from task 1
        self._builder = HeapBuilder()

    # returns the heap's nodes in level order (index 0 is the root)
    def bst_to_min_heap(self, bst):
        # in_order() gives the BST values, then task 1 builds the heap
        root = self._builder.create_min_heap(bst.in_order())
        return self._level_order(root)

    def bst_to_max_heap(self, bst):
        root = self._builder.create_max_heap(bst.in_order())
        return self._level_order(root)

    def _level_order(self, root):
        # The heap is a complete tree, so level order matches array order.
        if root is None:
            return []
        # BFS: a queue visits the nodes one level at a time, left to right
        nodes, queue = [], deque([root])
        while queue:
            node = queue.popleft()
            nodes.append(node)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        return nodes
