import os
import tempfile
import unittest
from unittest import mock

import main


class TestEntry(unittest.TestCase):
    def test_entry_is_valid_single_line_within_limit(self):
        self.assertEqual(main.validate(main.ENTRY), main.ENTRY)
        self.assertGreaterEqual(len(main.ENTRY), 1)
        self.assertLessEqual(len(main.ENTRY), 160)
        self.assertNotIn("\n", main.ENTRY)

    def test_entry_mentions_alarm_keys_and_patience(self):
        lowered = main.ENTRY.lower()
        for word in ("monday", "alarm", "keys", "patience"):
            self.assertIn(word, lowered)

    def test_validate_rejects_multiline_and_overlong(self):
        with self.assertRaises(ValueError):
            main.validate("line one\nline two")
        with self.assertRaises(ValueError):
            main.validate("x" * 161)
        with self.assertRaises(ValueError):
            main.validate("")

    def test_write_entry_creates_entry_txt(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = main.write_entry(directory=tmp)
            self.assertEqual(os.path.basename(path), "entry.txt")
            with open(path, encoding="utf-8") as fh:
                self.assertEqual(fh.read().strip(), main.ENTRY)

    def test_output_dir_env_override(self):
        with tempfile.TemporaryDirectory() as tmp:
            with mock.patch.dict(os.environ, {"MAKEFUN_OUTPUT_DIR": tmp}):
                self.assertEqual(main.output_dir(), tmp)
                path = main.write_entry()
                self.assertTrue(path.startswith(tmp))
                self.assertTrue(os.path.exists(path))


if __name__ == "__main__":
    unittest.main()
