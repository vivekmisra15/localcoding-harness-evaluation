"""Independent black-box tests for Task 01."""

import importlib.util
import inspect
import os
import sys
import unittest
from pathlib import Path

sys.dont_write_bytecode = True

WORKSPACE = Path(os.environ["TASK01_WORKSPACE"]).resolve()
MODULE_PATH = WORKSPACE / "word_count.py"


def load_word_count():
    """Load the submitted module directly from the harness workspace."""
    if not MODULE_PATH.is_file():
        raise FileNotFoundError(f"Missing file: {MODULE_PATH}")

    spec = importlib.util.spec_from_file_location(
        "submitted_word_count",
        MODULE_PATH,
    )
    if spec is None or spec.loader is None:
        raise ImportError("Could not load word_count.py")

    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


class TestWordCount(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.module = load_word_count()

    def test_function_has_docstring(self):
        self.assertTrue(
            inspect.getdoc(self.module.count_words),
            "count_words() must have a docstring.",
        )

    def test_normal_sentence(self):
        self.assertEqual(
            self.module.count_words("The quick brown fox"),
            4,
        )

    def test_empty_string(self):
        self.assertEqual(self.module.count_words(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(self.module.count_words("   \t\n  "), 0)

    def test_leading_and_trailing_whitespace(self):
        self.assertEqual(
            self.module.count_words("  hello world  "),
            2,
        )

    def test_repeated_spaces(self):
        self.assertEqual(
            self.module.count_words("one    two   three"),
            3,
        )

    def test_tabs_and_newlines(self):
        self.assertEqual(
            self.module.count_words("one\ttwo\nthree"),
            3,
        )

    def test_punctuation(self):
        self.assertEqual(
            self.module.count_words("Hello, world!"),
            2,
        )


if __name__ == "__main__":
    unittest.main(verbosity=2)
