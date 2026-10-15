from dataclasses import dataclass


def normalize_key(name):
    """Comparison key for last names: case-insensitive, padding ignored."""
    return name.strip().lower()


@dataclass(frozen=True)
class Student:
    student_number: str
    last_name: str
    department: str
    program: str
    year: str

    def key(self):
        return normalize_key(self.last_name)

    def to_line(self):
        """Fixed-width record text (same layout as the input, minus the op code)."""
        return (
            self.student_number.ljust(7)
            + self.last_name.ljust(25)
            + self.department.ljust(4)
            + self.program.ljust(4)
            + self.year.ljust(1)
        )
