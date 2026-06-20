import io
import json
import unittest
from contextlib import redirect_stderr, redirect_stdout
from pathlib import Path
from tempfile import TemporaryDirectory

from wordfreq.cli import main


class CliTests(unittest.TestCase):
    def test_json_output_includes_totals(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'notes.txt'
            path.write_text('beta alpha beta', encoding='utf-8')
            out = io.StringIO()
            with redirect_stdout(out):
                code = main([str(path), '--top', '2', '--json'])
        payload = json.loads(out.getvalue())
        self.assertEqual(code, 0)
        self.assertEqual(payload['files'], 1)
        self.assertEqual(payload['tokens'], 3)
        self.assertEqual(payload['top'][0], {'word': 'beta', 'count': 2})

    def test_missing_file_returns_two(self):
        err = io.StringIO()
        with redirect_stderr(err):
            code = main(['missing-notes.txt'])
        self.assertEqual(code, 2)
        self.assertIn('file not found', err.getvalue())

    def test_negative_top_returns_two(self):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'notes.txt'
            path.write_text('alpha', encoding='utf-8')
            err = io.StringIO()
            with redirect_stderr(err):
                code = main([str(path), '--top', '-1'])
        self.assertEqual(code, 2)
        self.assertIn('--top must be zero or greater', err.getvalue())


if __name__ == '__main__':
    unittest.main()
