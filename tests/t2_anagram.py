import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

from anagram import count_anagram_roots


class AnagramTests(unittest.TestCase):
    def setUp(self):
        # Each test gets a temporary file that is deleted after the test.
        self.folder = TemporaryDirectory()
        self.addCleanup(self.folder.cleanup)
        self.file_path = Path(self.folder.name) / "sample.txt"

    def check_count(self, text, expected):
        self.file_path.write_text(text, encoding="utf-8")
        self.assertEqual(count_anagram_roots(self.file_path), expected)

    def test_empty_file(self):
        self.check_count("", 0)

    def test_only_delimiters(self):
        self.check_count(" ,.!?\n\t---___ ", 0)

    def test_single_word(self):
        self.check_count("mango", 1)

    def test_anagrams_share_one_root(self):
        self.check_count("mango gonma", 1)

    def test_repeated_words_are_skipped(self):
        self.check_count("cat cat cat", 1)

    def test_multiple_anagram_groups(self):
        # Roots: agmno, act, and dgo.
        self.check_count("mango gonma cat tac dog god", 3)

    def test_punctuation_and_whitespace_split_words(self):
        self.check_count("cat,tac.dog!god\tmango\ngonma", 3)

    def test_roots_are_shared_across_lines(self):
        self.check_count("mango\n\ngonma\ncat\ntac\n", 2)

    def test_digits_are_part_of_words(self):
        self.check_count("123 321 a1 1a", 2)

    def test_capitalization_is_significant(self):
        self.check_count("Cat cat", 2)

    def test_character_counts_matter(self):
        # These have the same letters, but different numbers of each letter.
        self.check_count("ab aab abb", 3)

    def test_hash_collision_does_not_merge_different_roots(self):
        # 'bp' and 'eee' share bucket 3346, but they are different roots.
        self.check_count("bp eee", 2)

    def test_non_ascii_characters_are_delimiters(self):
        # The assignment allows only a-z, A-Z, and 0-9 within words.
        self.check_count("catétac", 1)

    def test_many_lines(self):
        self.check_count("mango gonma\ncat tac\n" * 1000, 2)

    def test_missing_file(self):
        with self.assertRaises(FileNotFoundError):
            count_anagram_roots(self.file_path)


def run_tests():
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(AnagramTests)
    return unittest.TextTestRunner(verbosity=2).run(suite)


if __name__ == "__main__":
    unittest.main(verbosity=2)
