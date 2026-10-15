import unittest

from ds_heap.bst import BST
from ds_heap.bst_to_heap_transformer import BSTToHeapTransformer
from tests.helpers import is_complete, is_heap


# builds a BST by inserting the values one at a time
def make_bst(values):
    bst = BST()
    for v in values:
        bst.insert(v)
    return bst


class BSTTest(unittest.TestCase):
    def test_in_order_is_sorted(self):
        bst = make_bst([5, 3, 8, 1, 4, 7, 9, 3])
        self.assertEqual(bst.in_order(), [1, 3, 3, 4, 5, 7, 8, 9])

    def test_contains(self):
        bst = make_bst([5, 3, 8])
        self.assertTrue(bst.contains(8))
        self.assertFalse(bst.contains(6))


class BSTToHeapTransformerTest(unittest.TestCase):
    def setUp(self):
        self.transformer = BSTToHeapTransformer()
        self.cases = [
            [],
            [1],
            [5, 3, 8, 1, 4, 7, 9],
            [1, 2, 3, 4, 5],  # skewed BST (a linked list)
            [5, 4, 3, 2, 1],
            [4, 4, 2, 4, 6],  # duplicates
        ]

    def check(self, nodes, bst, is_min):
        # same values as the BST, and a valid heap (order + shape)
        self.assertEqual(sorted(n.data for n in nodes), bst.in_order())
        if nodes:
            self.assertTrue(is_heap(nodes[0], is_min))
            self.assertTrue(is_complete(nodes[0]))

    def test_min_heap(self):
        for case in self.cases:
            bst = make_bst(case)
            nodes = self.transformer.bst_to_min_heap(bst)
            self.check(nodes, bst, True)

    def test_max_heap(self):
        for case in self.cases:
            bst = make_bst(case)
            nodes = self.transformer.bst_to_max_heap(bst)
            self.check(nodes, bst, False)

    def test_roots(self):
        bst = make_bst([5, 3, 8, 1, 4, 7, 9])
        self.assertEqual(self.transformer.bst_to_min_heap(bst)[0].data, 1)
        self.assertEqual(self.transformer.bst_to_max_heap(bst)[0].data, 9)

    def test_level_order_links(self):
        # the list should be in level order, so the children of nodes[i]
        # are nodes[2i+1] and nodes[2i+2]
        nodes = self.transformer.bst_to_min_heap(make_bst([5, 3, 8, 1, 2]))
        for i, node in enumerate(nodes):
            left = nodes[2 * i + 1] if 2 * i + 1 < len(nodes) else None
            right = nodes[2 * i + 2] if 2 * i + 2 < len(nodes) else None
            self.assertIs(node.left, left)
            self.assertIs(node.right, right)

    def test_bst_not_modified(self):
        # transforming should only read the BST, not change it
        bst = make_bst([5, 3, 8, 1, 4])
        self.transformer.bst_to_min_heap(bst)
        self.transformer.bst_to_max_heap(bst)
        self.assertEqual(bst.in_order(), [1, 3, 4, 5, 8])

    def test_empty_bst(self):
        self.assertEqual(self.transformer.bst_to_min_heap(BST()), [])
        self.assertEqual(self.transformer.bst_to_max_heap(BST()), [])


if __name__ == "__main__":
    unittest.main()
