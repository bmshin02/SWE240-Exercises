"""Run from the project folder with: python3 -B -m unittest -v tests.t3_queue

poll() is expected to return the front element without removing it.
Empty dequeue/poll operations are expected to raise IndexError.
"""

import unittest

from queue import Queue


class TestQueue(unittest.TestCase):
    def setUp(self):
        self.q = Queue()

    def test_new_queue_is_empty(self):
        self.assertTrue(self.q.is_empty())
        self.assertEqual(self.q.size(), 0)

    def test_enqueue_updates_size(self):
        self.q.enqueue("a")
        self.assertFalse(self.q.is_empty())
        self.assertEqual(self.q.size(), 1)
        self.q.enqueue("b")
        self.assertEqual(self.q.size(), 2)

    def test_dequeue_is_fifo(self):
        for item in (10, 20, 30):
            self.q.enqueue(item)
        for expected, remaining in ((10, 2), (20, 1), (30, 0)):
            self.assertEqual(self.q.dequeue(), expected)
            self.assertEqual(self.q.size(), remaining)
        self.assertTrue(self.q.is_empty())

    def test_poll_does_not_remove_front(self):
        self.q.enqueue("first")
        self.q.enqueue("second")
        self.assertEqual(self.q.poll(), "first")
        self.assertEqual(self.q.poll(), "first")
        self.assertEqual(self.q.size(), 2)
        self.assertEqual(self.q.dequeue(), "first")
        self.assertEqual(self.q.poll(), "second")

    def test_dequeue_empty_raises(self):
        with self.assertRaises(IndexError):
            self.q.dequeue()
        self.assertTrue(self.q.is_empty())

    def test_poll_empty_raises(self):
        with self.assertRaises(IndexError):
            self.q.poll()
        self.assertTrue(self.q.is_empty())

    def test_queues_have_independent_storage(self):
        other = Queue()
        self.q.enqueue(1)
        self.assertTrue(other.is_empty())
        self.assertEqual(self.q.dequeue(), 1)

    def test_accepts_none_duplicates_and_objects(self):
        item = [1, 2]
        for value in (None, "same", "same", item):
            self.q.enqueue(value)
        self.assertIsNone(self.q.dequeue())
        self.assertEqual(self.q.dequeue(), "same")
        self.assertEqual(self.q.dequeue(), "same")
        self.assertIs(self.q.dequeue(), item)

    def test_reuse_after_emptying(self):
        self.q.enqueue(1)
        self.assertEqual(self.q.dequeue(), 1)
        self.q.enqueue(2)
        self.assertEqual(self.q.dequeue(), 2)
        self.assertTrue(self.q.is_empty())

    def test_wraparound_preserves_order(self):
        capacity = len(self.q.data)
        for value in range(capacity):
            self.q.enqueue(value)
        for expected in range(capacity // 2):
            self.assertEqual(self.q.dequeue(), expected)
        for value in range(capacity, capacity + capacity // 2):
            self.q.enqueue(value)
        for expected in range(capacity // 2, capacity + capacity // 2):
            self.assertEqual(self.q.dequeue(), expected)
        self.assertTrue(self.q.is_empty())

    def test_growth_preserves_order(self):
        capacity = len(self.q.data)
        count = capacity * 3 + 1
        for value in range(count):
            self.q.enqueue(value)
        self.assertGreater(len(self.q.data), capacity)
        self.assertEqual(self.q.size(), count)
        for expected in range(count):
            self.assertEqual(self.q.dequeue(), expected)

    def test_growth_after_wraparound_preserves_order(self):
        capacity = len(self.q.data)
        for value in range(capacity):
            self.q.enqueue(value)
        for expected in range(capacity // 2):
            self.assertEqual(self.q.dequeue(), expected)
        for value in range(capacity, capacity * 2 + 1):
            self.q.enqueue(value)
        self.assertGreater(len(self.q.data), capacity)
        for expected in range(capacity // 2, capacity * 2 + 1):
            self.assertEqual(self.q.dequeue(), expected)
        self.assertTrue(self.q.is_empty())

    def test_dequeue_releases_removed_slot(self):
        self.q.enqueue(object())
        old_front = self.q.front
        self.q.dequeue()
        self.assertIsNone(self.q.data[old_front])


if __name__ == "__main__":
    unittest.main(verbosity=2)
