import os
import sys

from bst import BST
from record_parser import parse_line

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_INPUT = os.path.join(BASE_DIR, "data", "tree-input.txt")
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
INORDER_OUTPUT = os.path.join(OUTPUT_DIR, "inorder-output.txt")
LEVELORDER_OUTPUT = os.path.join(OUTPUT_DIR, "levelorder-output.txt")


def load_tree(path):
    """Build a BST by applying each I/D line of the input file in order."""
    tree = BST()
    with open(path, encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            if not line.strip():
                continue
            try:
                op, student = parse_line(line)
            except ValueError as err:
                raise ValueError(f"line {line_number}: {err}") from err
            if op == "I":
                tree.insert(student)
            else:
                tree.delete(student.last_name)
    return tree


def write_nodes(path, nodes):
    """Write one fixed-width student record per line."""
    os.makedirs(os.path.dirname(os.path.abspath(path)), exist_ok=True)
    with open(path, "w", encoding="utf-8") as out:
        for node in nodes:
            out.write(node.data.to_line() + "\n")


def main(argv):
    input_path = argv[1] if len(argv) > 1 else DEFAULT_INPUT
    tree = load_tree(input_path)
    write_nodes(INORDER_OUTPUT, tree.in_order_traversal())          # Task 2
    write_nodes(LEVELORDER_OUTPUT, tree.level_order_traversal())    # Task 3
    print(f"Wrote {os.path.relpath(INORDER_OUTPUT)} and {os.path.relpath(LEVELORDER_OUTPUT)}")


if __name__ == "__main__":
    main(sys.argv)
