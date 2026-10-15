import os
import tempfile
import unittest

from main import DEFAULT_INPUT, load_tree, write_nodes
from record_parser import parse_line


def record(op, name, number="0000001"):
    return op + number + name.ljust(25) + "0251" + "CT".ljust(4) + "1"


def write_input(directory, text):
    path = os.path.join(directory, "in.txt")
    with open(path, "w", newline="") as f:  # newline="" keeps \r\n as written
        f.write(text)
    return path


def last_names(tree):
    return [n.data.last_name for n in tree.in_order_traversal()]


class LoadTreeTests(unittest.TestCase):
    def test_applies_inserts_and_deletes_in_order(self):
        lines = [record("I", "Mid"), record("I", "Low"), record("I", "High"), record("D", "Low")]
        with tempfile.TemporaryDirectory() as d:
            tree = load_tree(write_input(d, "\n".join(lines)))
        self.assertEqual(last_names(tree), ["High", "Mid"])

    def test_handles_crlf_blank_lines_and_no_trailing_newline(self):
        text = record("I", "B") + "\r\n\r\n" + record("I", "A") + "\r\n" + record("I", "C")
        with tempfile.TemporaryDirectory() as d:
            tree = load_tree(write_input(d, text))
        self.assertEqual(last_names(tree), ["A", "B", "C"])

    def test_delete_of_missing_name_is_harmless(self):
        text = record("I", "A") + "\n" + record("D", "Nobody")
        with tempfile.TemporaryDirectory() as d:
            tree = load_tree(write_input(d, text))
        self.assertEqual(last_names(tree), ["A"])

    def test_malformed_line_reports_line_number(self):
        text = record("I", "A") + "\nshort line\n"
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError, "line 2"):
                load_tree(write_input(d, text))

    def test_empty_file_gives_empty_tree(self):
        with tempfile.TemporaryDirectory() as d:
            tree = load_tree(write_input(d, ""))
        self.assertIsNone(tree.root)


class WriteNodesTests(unittest.TestCase):
    def test_writes_one_fixed_width_record_per_line(self):
        text = record("I", "B", "0000002") + "\n" + record("I", "A", "0000001")
        with tempfile.TemporaryDirectory() as d:
            tree = load_tree(write_input(d, text))
            out = os.path.join(d, "out.txt")
            write_nodes(out, tree.in_order_traversal())
            with open(out) as f:
                lines = f.read().splitlines()
        self.assertEqual(lines, [record("I", "A", "0000001")[1:], record("I", "B", "0000002")[1:]])


class SampleFileTests(unittest.TestCase):
    def test_sample_input_in_order_matches_sorted_names(self):
        tree = load_tree(DEFAULT_INPUT)
        with open(DEFAULT_INPUT) as f:
            expected = sorted((parse_line(l)[1].last_name for l in f if l.strip()), key=str.lower)
        self.assertEqual(last_names(tree), expected)
        self.assertEqual(len(expected), 31)

    def test_sample_input_root_is_first_record(self):
        self.assertEqual(load_tree(DEFAULT_INPUT).root.data.last_name, "McKay")


if __name__ == "__main__":
    unittest.main()
