import unittest
from collections import Counter
from pathlib import Path
from tempfile import TemporaryDirectory

from wordfreq.counter import CountOptions, FrequencyResult, count_files, count_text


class CountTextTests(unittest.TestCase):
    def test_case_insensitive_by_default(self):
        counts, tokens = count_text('Log log LOG')
        self.assertEqual(tokens, 3)
        self.assertEqual(counts['log'], 3)

    def test_min_length_skips_short_tokens(self):
        counts, tokens = count_text('a bb ccc', CountOptions(min_length=2))
        self.assertEqual(tokens, 2)
        self.assertNotIn('a', counts)
        self.assertEqual(counts['bb'], 1)


class FrequencyResultTests(unittest.TestCase):
    def test_top_breaks_ties_by_word(self):
        result = FrequencyResult(counts=Counter({'beta': 2, 'alpha': 2, 'gamma': 3}))
        rows = result.top(2)
        self.assertEqual([row.word for row in rows], ['gamma', 'alpha'])

    def test_top_zero_is_empty(self):
        result = FrequencyResult(counts=Counter({'alpha': 1}))
        self.assertEqual(result.top(0), [])

    def test_top_returns_all_when_limit_is_large(self):
        result = FrequencyResult(counts=Counter({'alpha': 1, 'beta': 1}))
        self.assertEqual(len(result.top(10)), 2)


class CountFilesTests(unittest.TestCase):
    def test_counts_across_files(self):
        with TemporaryDirectory() as tmp:
            first = Path(tmp) / 'one.txt'
            second = Path(tmp) / 'two.txt'
            first.write_text('alpha beta', encoding='utf-8')
            second.write_text('beta gamma', encoding='utf-8')
            result = count_files([first, second])
        self.assertEqual(result.files_read, 2)
        self.assertEqual(result.tokens_seen, 4)
        self.assertEqual(result.counts['beta'], 2)


if __name__ == '__main__':
    unittest.main()
