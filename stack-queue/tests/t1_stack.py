import unittest

from stack import Stack


class TestStack(unittest.TestCase):
    def setUp(self):
        self.s = Stack()

    def test_new_stack_is_empty(self):
        self.assertEqual(self.s.data, [])
        self.assertEqual(self.s.size(), 0)

    def test_stacks_have_independent_data(self):
        other = Stack()
        self.s.push(1)
        self.assertEqual(other.data, [])
        self.assertEqual(other.size(), 0)

    def test_push_increases_size(self):
        self.s.push(1)
        self.s.push(2)
        self.assertEqual(self.s.size(), 2)
        self.assertEqual(self.s.data, [1, 2])

    def test_pop_is_lifo(self):
        for x in (1, 2, 3):
            self.s.push(x)
        self.assertEqual(self.s.pop(), 3)
        self.assertEqual(self.s.pop(), 2)
        self.assertEqual(self.s.pop(), 1)
        self.assertEqual(self.s.size(), 0)

    def test_pop_removes_only_top_item(self):
        self.s.push("a")
        self.s.push("b")
        self.s.pop()
        self.assertEqual(self.s.data, ["a"])
        self.assertEqual(self.s.size(), 1)

    def test_peek_does_not_remove(self):
        self.s.push("a")
        self.s.push("b")
        self.assertEqual(self.s.peek(), "b")
        self.assertEqual(self.s.size(), 2)
        self.assertEqual(self.s.data, ["a", "b"])

    def test_peek_single_item(self):
        self.s.push(42)
        self.assertEqual(self.s.peek(), 42)
        self.assertEqual(self.s.data, [42])

    def test_pop_empty_raises(self):
        with self.assertRaises(IndexError):
            self.s.pop()
        self.assertEqual(self.s.size(), 0)

    def test_peek_empty_raises(self):
        with self.assertRaises(IndexError):
            self.s.peek()
        self.assertEqual(self.s.size(), 0)

    def test_mixed_types_and_reuse(self):
        self.s.push(1)
        self.s.push("two")
        self.s.push([3])
        self.assertEqual(self.s.pop(), [3])
        self.s.push(4)
        self.assertEqual(self.s.pop(), 4)
        self.assertEqual(self.s.pop(), "two")
        self.assertEqual(self.s.pop(), 1)

    def test_push_preserves_object_identity(self):
        item = [1, 2]
        self.s.push(item)
        self.assertIs(self.s.data[-1], item)

    def test_push_accepts_none_and_duplicates(self):
        for item in (None, "same", "same"):
            self.s.push(item)
        self.assertEqual(self.s.data, [None, "same", "same"])
        self.assertEqual(self.s.size(), 3)

    def test_stack_can_be_reused_after_emptying(self):
        self.s.push(1)
        self.s.pop()
        self.assertEqual(self.s.size(), 0)
        self.s.push(2)
        self.assertEqual(self.s.data, [2])
        self.assertEqual(self.s.size(), 1)


if __name__ == "__main__":
    unittest.main()
