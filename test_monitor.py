
import unittest
import tempfile
import os

from log_analyzer import analyze_logs


class TestLogAnalyzer(unittest.TestCase):

    def test_log_counting(self):
        content = (
            "2026-12-13 09:00:00 INFO Server started\n"
            "2026-12-13 09:05:00 ERROR Database failed\n"
            "2026-12-13 09:10:00 CRITICAL Disk full\n"
        )

        with tempfile.NamedTemporaryFile(
            mode="w", delete=False
        ) as file:
            file.write(content)
            path = file.name

        try:
            counts, critical = analyze_logs(path)

            self.assertEqual(counts["INFO"], 1)
            self.assertEqual(counts["ERROR"], 1)
            self.assertEqual(counts["CRITICAL"], 1)
            self.assertEqual(len(critical), 1)
        finally:
            os.remove(path)


if __name__ == "__main__":
    unittest.main()
