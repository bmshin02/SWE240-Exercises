import re

from hashtable import HashTable


def read_anagram_roots(file_path):
    table = HashTable(capacity=10007)

    # Read one line at a time so the whole novel is never in memory.
    with open(file_path, "r", encoding="utf-8") as novel:
        for line in novel:
            words = re.split(r"[^a-zA-Z0-9]+", line)

            for word in words:
                if not word:
                    continue

                # Step 1: sort the word's characters to get its anagram root.
                root = "".join(sorted(word))
                # Step 2: insert the root; insert skips roots already stored.
                table.insert(root)

    return table


def count_anagram_roots(file_path):
    # Step 3: the number of unique roots is the table's size.
    return read_anagram_roots(file_path).size()


def print_anagram_results(file_path):
    print(f"File: {file_path}")
    print(f"Unique anagram roots: {count_anagram_roots(file_path)}")
