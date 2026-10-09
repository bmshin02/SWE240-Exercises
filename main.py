import sys

from anagram import count_anagram_roots
from t1_hashtable import run_tests as run_hashtable_tests
from t2_anagram import run_tests as run_anagram_tests


if __name__ == "__main__":
    if len(sys.argv) == 2:
        count = count_anagram_roots(sys.argv[1])
        print(f"Unique anagram roots: {count}")
    elif len(sys.argv) == 1:
        hashtable_result = run_hashtable_tests()
        anagram_result = run_anagram_tests()
        passed = hashtable_result.wasSuccessful() and anagram_result.wasSuccessful()
        raise SystemExit(0 if passed else 1)
    else:
        raise SystemExit("Usage: python3 main.py [text-file]")
