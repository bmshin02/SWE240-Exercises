import unittest

from hashtable import HashTable


class HashTableTests(unittest.TestCase):
    def test_new_table_is_empty(self):
        table = HashTable(capacity=10)
        self.assertEqual(table.size(), 0)
        self.assertEqual(table.HashTable, [[] for _ in range(10)])

    def test_insert_string(self):
        table = HashTable()
        table.insert("apple")
        self.assertIn("apple", table.HashTable[table.hash("apple")])
        self.assertEqual(table.size(), 1)

    def test_collision_keeps_both_keys(self):
        # With 10 buckets, these strings both hash to index 6.
        table = HashTable()
        table.insert("abc")
        table.insert("dog")
        self.assertEqual(table.hash("abc"), table.hash("dog"))
        self.assertEqual(table.HashTable[table.hash("abc")], ["abc", "dog"])
        self.assertEqual(table.size(), 2)

    def test_duplicate_does_not_increase_size(self):
        table = HashTable()
        table.insert("apple")
        table.insert("apple")
        self.assertEqual(table.size(), 1)
        self.assertEqual(table.HashTable[table.hash("apple")], ["apple"])

    def test_empty_and_unicode_strings(self):
        table = HashTable()
        keys = ["", "café", "你好"]
        for key in keys:
            with self.subTest(key=key):
                table.insert(key)
                self.assertIn(key, table.HashTable[table.hash(key)])
        self.assertEqual(table.size(), len(keys))

    def test_capacity_stays_fixed(self):
        table = HashTable(capacity=3)
        for number in range(20):
            key = str(number)
            table.insert(key)
            self.assertGreaterEqual(table.hash(key), 0)
            self.assertLess(table.hash(key), 3)
        self.assertEqual(len(table.HashTable), 3)
        self.assertEqual(table.size(), 20)
        for number in range(20):
            key = str(number)
            self.assertIn(key, table.HashTable[table.hash(key)])

    def test_single_bucket_handles_collisions(self):
        table = HashTable(capacity=1)
        table.insert("apple")
        table.insert("banana")
        self.assertEqual(table.HashTable[0], ["apple", "banana"])
        self.assertEqual(table.size(), 2)

    def test_character_order_changes_hash(self):
        table = HashTable(capacity=10007)
        self.assertNotEqual(table.hash("ab"), table.hash("ba"))

    def test_buckets_are_independent(self):
        table = HashTable()
        table.insert("a")
        for index, bucket in enumerate(table.HashTable):
            if index != table.hash("a"):
                self.assertEqual(bucket, [])

    def test_invalid_capacity(self):
        for capacity in [0, -1, 2.5, "10"]:
            with self.subTest(capacity=capacity):
                with self.assertRaises(ValueError):
                    HashTable(capacity=capacity)

    def test_non_string_keys_are_rejected(self):
        table = HashTable()
        for key in [42, None, ["apple"]]:
            with self.subTest(key=key):
                with self.assertRaises(TypeError):
                    table.hash(key)
                with self.assertRaises(TypeError):
                    table.insert(key)
        self.assertEqual(table.size(), 0)


def run_tests():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(HashTableTests)
    return unittest.TextTestRunner(verbosity=2).run(suite)


if __name__ == "__main__":
    unittest.main(verbosity=2)
