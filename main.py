from pathlib import Path
import runpy
import unittest


def main():
    test_path = Path(__file__).with_name("t2_arithmetic_expression")
    test_namespace = runpy.run_path(str(test_path))
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(
        test_namespace["TestEvaluate"]
    )
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1

if __name__ == "__main__":
    raise SystemExit(main())
