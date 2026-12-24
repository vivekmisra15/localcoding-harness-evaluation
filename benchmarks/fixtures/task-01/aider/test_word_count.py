import unittest
from word_count import count_words

class TestWordCount(unittest.TestCase):
    def test_normal_sentence(self):
        self.assertEqual(count_words("Hello, world!"), 2)

    def test_empty_string(self):
        self.assertEqual(count_words(""), 0)

    def test_whitespace_only(self):
        self.assertEqual(count_words("   "), 0)

    def test_leading_and_trailing_whitespace(self):
        self.assertEqual(count_words("   Hello, world!   "), 2)

    def test_multiple_spaces(self):
        self.assertEqual(count_words("Hello,   world!"), 2)

    def test_tabs(self):
        self.assertEqual(count_words("Hello,\tworld!"), 2)

    def test_newlines(self):
        self.assertEqual(count_words("Hello,\nworld!"), 2)

    def test_punctuation(self):
        self.assertEqual(count_words("Hello, world!"), 2)

if __name__ == '__main__':
    unittest.main()
