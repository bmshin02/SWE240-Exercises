"""Run from the project folder with: python3 -B -m unittest -v tests.t4_stack_with_two_queues"""

import unittest

from stack_with_two_qs import StackWithTwoQs


class TestStackWithTwoQueues(unittest.TestCase):
    def setUp(self):
        self.stack = StackWithTwoQs()

    def test_new_stack_is_empty(self):
        self.assertTrue(self.stack.is_empty())

    def test_new_stack_size_is_zero(self):
        self.assertEqual(self.stack.size(), 0)

    def test_push_updates_size(self):
        self.stack.push(10)
        self.assertFalse(self.stack.is_empty())
        self.assertEqual(self.stack.size(), 1)
        self.stack.push(20)
        self.assertEqual(self.stack.size(), 2)

    def test_single_item(self):
        self.stack.push(42)
        self.assertEqual(self.stack.peek(), 42)
        self.assertEqual(self.stack.pop(), 42)
        self.assertTrue(self.stack.is_empty())
        self.assertEqual(self.stack.size(), 0)

    def test_pop_is_lifo(self):
        for value in (10, 20, 30):
            self.stack.push(value)
        for expected, remaining in ((30, 2), (20, 1), (10, 0)):
            self.assertEqual(self.stack.pop(), expected)
            self.assertEqual(self.stack.size(), remaining)
        self.assertTrue(self.stack.is_empty())

    def test_peek_does_not_remove(self):
        self.stack.push("a")
        self.stack.push("b")
        self.assertEqual(self.stack.peek(), "b")
        self.assertEqual(self.stack.peek(), "b")
        self.assertEqual(self.stack.size(), 2)
        self.assertEqual(self.stack.pop(), "b")
        self.assertEqual(self.stack.peek(), "a")

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.pop()

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.stack.peek()

    def test_interleaved_push_and_pop(self):
        self.stack.push(1)
        self.stack.push(2)
        self.assertEqual(self.stack.pop(), 2)
        self.stack.push(3)
        self.stack.push(4)
        self.assertEqual(self.stack.pop(), 4)
        self.assertEqual(self.stack.pop(), 3)
        self.assertEqual(self.stack.pop(), 1)
        self.assertTrue(self.stack.is_empty())

    def test_reuse_after_emptying(self):
        for value in range(15):
            self.stack.push(value)
            self.assertEqual(self.stack.pop(), value)
            self.assertTrue(self.stack.is_empty())
            self.assertEqual(self.stack.size(), 0)

    def test_instances_are_independent(self):
        other = StackWithTwoQs()
        self.stack.push(1)
        other.push(2)
        self.assertEqual(self.stack.pop(), 1)
        self.assertEqual(other.pop(), 2)

    def test_accepts_none_duplicates_and_objects(self):
        item = [1, 2]
        for value in (None, "same", "same", item):
            self.stack.push(value)
        self.assertIs(self.stack.pop(), item)
        self.assertEqual(self.stack.pop(), "same")
        self.assertEqual(self.stack.pop(), "same")
        self.assertIsNone(self.stack.pop())
        self.assertTrue(self.stack.is_empty())

    def test_many_items_preserve_lifo_through_queue_growth(self):
        for value in range(35):
            self.stack.push(value)
        self.assertEqual(self.stack.size(), 35)
        for expected in reversed(range(35)):
            self.assertEqual(self.stack.pop(), expected)
        self.assertTrue(self.stack.is_empty())


if __name__ == "__main__":
    unittest.main(verbosity=2)
