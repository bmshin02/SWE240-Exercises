# helper functions the tests use to check that a tree is really a heap


def is_heap(root, is_min):
    # check the heap order: every parent vs its children, all the way down
    if root is None:
        return True
    for child in (root.left, root.right):
        if child is not None:
            ok = root.data <= child.data if is_min else root.data >= child.data
            if not ok or not is_heap(child, is_min):
                return False
    return True


def is_complete(root):
    # check the shape: do a BFS and put None for missing children.
    # in a complete tree, once we see a None gap there can't be any real node after it
    queue, seen_gap = [root], False
    while queue:
        node = queue.pop(0)
        if node is None:
            seen_gap = True
        else:
            if seen_gap:
                return False
            queue.extend([node.left, node.right])
    return True


def values_of(root):
    # all the values in the tree, used to check nothing got lost or duplicated
    if root is None:
        return []
    return [root.data] + values_of(root.left) + values_of(root.right)
