import operator

from .node import Node

# Approach based on bottom-up heap construction from
# Goodrich et al., "Data Structures and Algorithms in Python", section 9.3.6.


class HeapBuilder:
    # both heaps use the same code, the only difference is the comparison:
    # operator.lt (a < b) makes a min-heap, operator.gt (a > b) makes a max-heap
    def create_min_heap(self, values):
        return self._build(values, operator.lt)

    def create_max_heap(self, values):
        return self._build(values, operator.gt)

    def _build(self, values, higher_priority):
        # higher_priority(a, b) is True when a belongs above b in the heap.
        arr = list(values)  # copy so the caller's list is not mutated
        # step 1: rearrange the list so it follows the heap order
        self._heapify(arr, higher_priority)
        # step 2: turn the list into linked Nodes and return the root
        return self._to_tree(arr)

    def _heapify(self, arr, higher_priority):
        n = len(arr)
        last_parent = (n - 2) // 2  # parent of the last index n-1
        # go backwards from the last parent to the root. leaves are already
        # valid heaps so we skip them, and by the time we reach index i
        # both of its subtrees are already heaps
        for i in range(last_parent, -1, -1):
            self._sift_down(arr, i, n, higher_priority)

    def _sift_down(self, arr, i, n, higher_priority):
        while True:
            # children of index i in the list (complete tree)
            left, right = 2 * i + 1, 2 * i + 2
            # find which of the node and its two children should be on top
            # (the left < n checks make sure the child actually exists)
            best = i
            if left < n and higher_priority(arr[left], arr[best]):
                best = left
            if right < n and higher_priority(arr[right], arr[best]):
                best = right
            if best == i:
                return  # heap order holds here, nothing more to fix
            # a child should be on top, so swap it up
            arr[i], arr[best] = arr[best], arr[i]
            i = best  # keep going down where the swapped value landed

    def _to_tree(self, arr):
        if not arr:
            return None  # empty list means no tree
        # make one Node per value, then connect them using the index formulas
        nodes = [Node(v) for v in arr]
        for i, node in enumerate(nodes):
            left, right = 2 * i + 1, 2 * i + 2
            if left < len(nodes):
                node.left = nodes[left]
            if right < len(nodes):
                node.right = nodes[right]
        return nodes[0]  # nodes[0] is the root
