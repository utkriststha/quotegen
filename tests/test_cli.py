import contextlib
import importlib
import io
from pathlib import Path
import unittest
from unittest.mock import patch

from quotegen import cli, pipeline


class CliTests(unittest.TestCase):
    def test_default_generates_one_without_upload(self):
        with patch('quotegen.cli.run') as run:
            cli.main([])
        run.assert_called_once_with(count=1, upload=False, title='DailyQuotes')

    def test_upload_requires_explicit_option(self):
        with patch('quotegen.cli.run') as run:
            cli.main(['--count', '6', '--upload', '--title', 'Quotes'])
        run.assert_called_once_with(count=6, upload=True, title='Quotes')

    def test_invalid_count_does_not_run(self):
        with patch('quotegen.cli.run') as run, contextlib.redirect_stderr(io.StringIO()):
            with self.assertRaises(SystemExit):
                cli.main(['--count', '0'])
        run.assert_not_called()

    def test_import_does_not_request_quotes(self):
        with patch('quotegen.quotes.get_zen_quotes') as fetch:
            importlib.reload(cli)
        fetch.assert_not_called()

    def test_filename_stays_in_output_directory(self):
        filename = pipeline.safe_filename('../../Author\\Name', '/../../category')
        self.assertEqual(Path(filename).name, filename)
        self.assertNotIn('\\', filename)
        self.assertLessEqual(len(filename), 150)
        self.assertEqual(pipeline.safe_filename('', ''), '_')
