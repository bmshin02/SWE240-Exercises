from student import Student

RECORD_LENGTH = 42  # op(1) number(7) last name(25) dept(4) program(4) year(1)


def parse_line(line):
    """Split one fixed-width input line into (op_code, Student)."""
    line = line.rstrip("\r\n")
    if len(line) < RECORD_LENGTH:
        raise ValueError(f"expected {RECORD_LENGTH} characters, got {len(line)}")
    op = line[0]
    if op not in ("I", "D"):
        raise ValueError(f"unknown operation code {op!r}")
    student = Student(
        student_number=line[1:8].strip(),
        last_name=line[8:33].strip(),
        department=line[33:37].strip(),
        program=line[37:41].strip(),
        year=line[41:42].strip(),
    )
    return op, student
