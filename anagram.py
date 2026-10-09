import re

from hashtable import HashTable


def count_anagram_roots(file_path):
    # More buckets reduce the number of keys we compare during insertion.
    table = HashTable(capacity=10007)

    with open(file_path, "r", encoding="utf-8") as novel:
        # Iterating over the file reads one line at a time.
        for line in novel:
            words = re.split(r"[^a-zA-Z0-9]+", line)

            for word in words:
                # Splitting can produce empty strings at line boundaries.
                if not word:
                    continue

                root = "".join(sorted(word))
                table.insert(root)

    return table.size()
