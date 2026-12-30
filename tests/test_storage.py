import os
from pathlib import Path
import tempfile
import unittest

from quotegen import storage


class FilesystemTests(unittest.TestCase):
    def test_history_and_logs_work_in_fresh_directory(self):
        previous = os.getcwd()
        with tempfile.TemporaryDirectory() as directory:
            try:
                os.chdir(directory)
                self.assertEqual(storage.load_used_quotes(), [])
                storage.save_used_quotes([{'q': 'Example'}])
                self.assertEqual(storage.load_used_quotes(), [{'q': 'Example'}])
                storage.log('Example')
                self.assertEqual(len(list(Path('logs').glob('*.txt'))), 1)
            finally:
                os.chdir(previous)
