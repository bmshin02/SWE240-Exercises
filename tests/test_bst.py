import unittest

from bst import BST
from student import Student


def make(name, number="0000001"):
    return Student(number, name, "0251", "CT", "1")


def build(*names):
    tree = BST()
    for i, name in enumerate(names):
        tree.insert(make(name, f"{i:07d}"))
    return tree


def last_names(nodes):
    return [n.data.last_name for n in nodes]


# Fixture tree, built by inserting M, C, S, A, E, P, W in that order:
#
#         M
#       /   \
#      C     S
#     / \   / \
#    A   E P   W
def base_tree():
    return build("M", "C", "S", "A", "E", "P", "W")


class EmptyTreeTests(unittest.TestCase):
    def test_new_tree_has_no_root(self):
        self.assertIsNone(BST().root)

    def test_traversals_of_empty_tree_are_empty_lists(self):
        tree = BST()
        self.assertEqual(tree.in_order_traversal(), [])
        self.assertEqual(tree.pre_order_traversal(), [])
        self.assertEqual(tree.post_order_traversal(), [])
        self.assertEqual(tree.level_order_traversal(), [])

    def test_search_and_delete_on_empty_tree(self):
        tree = BST()
        self.assertIsNone(tree.search("x"))
        self.assertFalse(tree.delete("x"))


class InsertSearchTests(unittest.TestCase):
    def test_first_insert_becomes_root(self):
        tree = BST()
        self.assertTrue(tree.insert(make("McKay")))
        self.assertEqual(tree.root.data.last_name, "McKay")

    def test_smaller_goes_left_larger_goes_right(self):
        tree = build("M", "C", "S")
        self.assertEqual(tree.root.left.data.last_name, "C")
        self.assertEqual(tree.root.right.data.last_name, "S")

    def test_ordering_ignores_case(self):
        tree = build("mckay", "BLACK", "Green")
        self.assertEqual(tree.root.left.data.last_name, "BLACK")
        self.assertEqual(tree.root.left.right.data.last_name, "Green")

    def test_search_finds_node_case_insensitively(self):
        tree = base_tree()
        self.assertEqual(tree.search("e").data.last_name, "E")
        self.assertEqual(tree.search("  W ").data.last_name, "W")

    def test_search_missing_returns_none(self):
        self.assertIsNone(base_tree().search("Z"))

    def test_duplicate_key_in_any_case_is_ignored(self):
        tree = build("McKay")
        self.assertFalse(tree.insert(make("MCKAY", "9999999")))
        self.assertEqual(last_names(tree.in_order_traversal()), ["McKay"])


class TraversalTests(unittest.TestCase):
    def test_in_order_is_ascending(self):
        self.assertEqual(
            last_names(base_tree().in_order_traversal()),
            ["A", "C", "E", "M", "P", "S", "W"],
        )

    def test_in_order_sorts_case_insensitively(self):
        tree = build("mckay", "LaPorte", "Black", "green")
        self.assertEqual(
            last_names(tree.in_order_traversal()),
            ["Black", "green", "LaPorte", "mckay"],
        )

    def test_level_order_goes_level_by_level_left_to_right(self):
        self.assertEqual(
            last_names(base_tree().level_order_traversal()),
            ["M", "C", "S", "A", "E", "P", "W"],
        )

    def test_level_order_on_lopsided_tree(self):
        tree = build("M", "C", "A", "S")
        self.assertEqual(last_names(tree.level_order_traversal()), ["M", "C", "S", "A"])

    def test_pre_order(self):
        self.assertEqual(
            last_names(base_tree().pre_order_traversal()),
            ["M", "C", "A", "E", "S", "P", "W"],
        )

    def test_post_order(self):
        self.assertEqual(
            last_names(base_tree().post_order_traversal()),
            ["A", "E", "C", "P", "W", "S", "M"],
        )

    def test_deep_chain_of_500_traverses(self):
        tree = build(*[f"n{i:04d}" for i in range(500)])
        self.assertEqual(len(tree.in_order_traversal()), 500)
        self.assertEqual(len(tree.level_order_traversal()), 500)


class DeleteTests(unittest.TestCase):
    def test_delete_leaf(self):
        tree = base_tree()
        self.assertTrue(tree.delete("A"))
        self.assertEqual(last_names(tree.level_order_traversal()), ["M", "C", "S", "E", "P", "W"])

    def test_delete_node_with_only_left_child(self):
        tree = build("M", "C", "S", "A")
        self.assertTrue(tree.delete("C"))
        self.assertEqual(last_names(tree.level_order_traversal()), ["M", "A", "S"])

    def test_delete_node_with_only_right_child(self):
        tree = build("M", "C", "S", "E")
        self.assertTrue(tree.delete("C"))
        self.assertEqual(last_names(tree.level_order_traversal()), ["M", "E", "S"])

    def test_delete_two_children_uses_predecessor(self):
        # Book §11.1.3: replace with predecessor (A), then remove A's old node.
        tree = base_tree()
        self.assertTrue(tree.delete("C"))
        self.assertEqual(last_names(tree.level_order_traversal()), ["M", "A", "S", "E", "P", "W"])

    def test_delete_root_with_two_children(self):
        tree = base_tree()
        self.assertTrue(tree.delete("M"))
        self.assertEqual(tree.root.data.last_name, "E")
        self.assertEqual(last_names(tree.level_order_traversal()), ["E", "C", "S", "A", "P", "W"])

    def test_delete_is_case_insensitive(self):
        tree = base_tree()
        self.assertTrue(tree.delete("a"))
        self.assertIsNone(tree.search("A"))

    def test_delete_missing_returns_false_and_leaves_tree_unchanged(self):
        tree = base_tree()
        self.assertFalse(tree.delete("Z"))
        self.assertEqual(
            last_names(tree.in_order_traversal()),
            ["A", "C", "E", "M", "P", "S", "W"],
        )

    def test_delete_only_node_empties_tree(self):
        tree = build("M")
        self.assertTrue(tree.delete("M"))
        self.assertIsNone(tree.root)
        self.assertEqual(tree.in_order_traversal(), [])

    def test_reinsert_after_delete(self):
        tree = base_tree()
        tree.delete("C")
        self.assertTrue(tree.insert(make("C")))
        self.assertEqual(
            last_names(tree.in_order_traversal()),
            ["A", "C", "E", "M", "P", "S", "W"],
        )

    def test_delete_each_node_keeps_order_valid(self):
        names = ["M", "C", "S", "A", "E", "P", "W"]
        for victim in names:
            tree = base_tree()
            tree.delete(victim)
            expected = sorted(n for n in names if n != victim)
            self.assertEqual(last_names(tree.in_order_traversal()), expected)


if __name__ == "__main__":
    unittest.main()
