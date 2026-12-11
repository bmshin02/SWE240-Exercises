import unittest

from node import Node
from student import Student, normalize_key


class StudentTests(unittest.TestCase):
    def test_normalize_key_strips_and_lowercases(self):
        self.assertEqual(normalize_key("  McKay  "), "mckay")

    def test_key_is_case_insensitive_last_name(self):
        s = Student("8534534", "McKay", "0251", "CT", "1")
        self.assertEqual(s.key(), "mckay")

    def test_to_line_is_fixed_width_without_op_code(self):
        s = Student("8534534", "McKay", "0251", "CT", "1")
        line = s.to_line()
        self.assertEqual(len(line), 41)
        self.assertEqual(line, "8534534" + "McKay".ljust(25) + "0251" + "CT".ljust(4) + "1")

    def test_node_starts_with_no_children(self):
        s = Student("8534534", "McKay", "0251", "CT", "1")
        node = Node(s)
        self.assertIs(node.data, s)
        self.assertIsNone(node.left)
        self.assertIsNone(node.right)


if __name__ == "__main__":
    unittest.main()
