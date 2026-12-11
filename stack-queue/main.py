from pathlib import Path
import unittest


def main():
    project_folder = Path(__file__).resolve().parent
    suite = unittest.defaultTestLoader.discover(
        start_dir=str(project_folder / "tests"),
        pattern="t[0-9]*.py",
        top_level_dir=str(project_folder),
    )
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    return 0 if result.wasSuccessful() else 1

if __name__ == "__main__":
    raise SystemExit(main())
