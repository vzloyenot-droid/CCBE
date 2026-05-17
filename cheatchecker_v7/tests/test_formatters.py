import unittest
import sys
import os
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))
from core.formatters import format_duration, mask_string

class TestFormatters(unittest.TestCase):
    def test_format_duration(self):
        self.assertEqual(format_duration(0), "00:00:00")
        self.assertEqual(format_duration(65), "00:01:05")
        self.assertEqual(format_duration(3600), "01:00:00")
        self.assertEqual(format_duration(3665), "01:01:05")
        self.assertEqual(format_duration(-1), "—")
        self.assertEqual(format_duration(None), "—")

    def test_mask_string(self):
        self.assertEqual(mask_string("1234567", show_full=True), "1234567")
        self.assertEqual(mask_string("1234", show_full=False), "1234")
        self.assertEqual(mask_string("12345", show_full=False), "12•••45")
        self.assertEqual(mask_string("76561198012345678", show_full=False), "7656••••••••5678")

if __name__ == '__main__':
    unittest.main()
