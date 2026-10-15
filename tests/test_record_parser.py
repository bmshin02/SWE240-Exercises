import unittest

from record_parser import parse_line
from student import Student


def record(op="I", number="8534534", name="McKay", dept="0251", prog="CT", year="1"):
    return op + number + name.ljust(25) + dept + prog.ljust(4) + year


class ParseLineTests(unittest.TestCase):
    def test_parses_all_fields_and_strips_padding(self):
        op, student = parse_line(record())
        self.assertEqual(op, "I")
        self.assertEqual(student, Student("8534534", "McKay", "0251", "CT", "1"))

    def test_parses_delete_code(self):
        op, _ = parse_line(record(op="D"))
        self.assertEqual(op, "D")

    def test_ignores_crlf_and_lf_endings(self):
        for ending in ("\n", "\r\n", ""):
            _, student = parse_line(record() + ending)
            self.assertEqual(student.year, "1")

    def test_to_line_round_trips(self):
        _, student = parse_line(record())
        self.assertEqual(student.to_line(), record()[1:])

    def test_short_line_raises(self):
        with self.assertRaises(ValueError):
            parse_line(record()[:30])

    def test_bad_op_code_raises(self):
        with self.assertRaises(ValueError):
            parse_line(record(op="X"))


if __name__ == "__main__":
    unittest.main()
