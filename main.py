import sys
from pathlib import Path

from anagram import print_anagram_results
from tests.t1_hashtable import run_tests as run_hashtable_tests
from tests.t2_anagram import run_tests as run_anagram_tests


if __name__ == "__main__":
    if len(sys.argv) == 2:
        print_anagram_results(sys.argv[1])
    elif len(sys.argv) == 1:
        hashtable_result = run_hashtable_tests()
        anagram_result = run_anagram_tests()
        passed = hashtable_result.wasSuccessful() and anagram_result.wasSuccessful()
        print(f"\nTests passed: {passed}")

        project_folder = Path(__file__).resolve().parent
        file_path = project_folder / "pride-and-prejudice.txt"
        print_anagram_results(file_path)
        raise SystemExit(0 if passed else 1)
    else:
        raise SystemExit("Usage: python3 main.py [text-file]")
