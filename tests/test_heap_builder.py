import unittest

from ds_heap.heap_builder import HeapBuilder
from tests.helpers import is_complete, is_heap, values_of


class HeapBuilderTest(unittest.TestCase):
    def setUp(self):
        self.builder = HeapBuilder()
        # edge cases: empty, one element, already sorted, reverse sorted,
        # all duplicates, negatives
        self.cases = [
            [],
            [7],
            [2, 1],
            [5, 3, 8, 1, 2],
            [1, 2, 3, 4, 5, 6, 7],
            [7, 6, 5, 4, 3, 2, 1],
            [4, 4, 4, 4],
            [-3, 10, 0, -8, 5, 5, 2],
        ]

    def test_min_heap(self):
        # for every case check order, shape, and that no values were lost
        for case in self.cases:
            root = self.builder.create_min_heap(case)
            self.assertTrue(is_heap(root, True), case)
            self.assertTrue(is_complete(root), case)
            self.assertEqual(sorted(values_of(root)), sorted(case))

    def test_max_heap(self):
        for case in self.cases:
            root = self.builder.create_max_heap(case)
            self.assertTrue(is_heap(root, False), case)
            self.assertTrue(is_complete(root), case)
            self.assertEqual(sorted(values_of(root)), sorted(case))

    def test_root_is_extreme(self):
        # min-heap root is the smallest value, max-heap root is the largest
        data = [5, 3, 8, 1, 2]
        self.assertEqual(self.builder.create_min_heap(data).data, 1)
        self.assertEqual(self.builder.create_max_heap(data).data, 8)

    def test_input_not_mutated(self):
        # we heapify a copy, so the original list should stay the same
        data = [5, 3, 8, 1, 2]
        self.builder.create_min_heap(data)
        self.assertEqual(data, [5, 3, 8, 1, 2])

    def test_empty_returns_none(self):
        self.assertIsNone(self.builder.create_min_heap([]))
        self.assertIsNone(self.builder.create_max_heap([]))


if __name__ == "__main__":
    unittest.main()
