import re

from hashtable import HashTable


def read_anagram_groups(file_path):
    table = HashTable(capacity=10007)
    # Each bucket has a matching list of word groups, one per stored root.
    groups = [[] for _ in range(len(table.HashTable))]

    with open(file_path, "r", encoding="utf-8") as novel:
        for line in novel:
            words = re.split(r"[^a-zA-Z0-9]+", line)

            for word in words:
                if not word:
                    continue

                root = "".join(sorted(word))
                table.insert(root)
                bucket_index = table.hash(root)
                root_index = table.HashTable[bucket_index].index(root)
                bucket_groups = groups[bucket_index]
                if root_index == len(bucket_groups):
                    bucket_groups.append([])

                word_group = bucket_groups[root_index]
                if word not in word_group:
                    word_group.append(word)

    return table, groups


def count_anagram_roots(file_path):
    table, _ = read_anagram_groups(file_path)
    return table.size()


def print_anagram_results(file_path):
    table, groups = read_anagram_groups(file_path)
    print(f"File: {file_path}")
    for bucket_index, bucket in enumerate(table.HashTable):
        for root_index, root in enumerate(bucket):
            words = groups[bucket_index][root_index]
            # print(f"{', '.join(words)} -> {root}")
    print(f"Unique anagram roots: {table.size()}")
