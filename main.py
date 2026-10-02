import unittest


def main():
    suite = unittest.defaultTestLoader.loadTestsFromName("test_stack")
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1

if __name__ == "__main__":
    raise SystemExit(main())
