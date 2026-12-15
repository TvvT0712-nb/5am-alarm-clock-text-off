"""Format tests for the 5 A.M. Alarm Clock Text-Off entry.

Gate from the kit: /output/entry.txt is UTF-8 text of 1 to 140
characters, not only white space. Judge brief adds: one short line,
ending with a period, an alarm clock texting at 5 A.M.
"""
import os
import tempfile
import unittest

import main


class TestEntry(unittest.TestCase):
    def test_every_candidate_fits_the_gate(self):
        for line, _scores in main.CANDIDATES:
            self.assertTrue(1 <= len(line) <= 140, (len(line), line))
            self.assertNotIn("\n", line)
            self.assertTrue(line.strip())
            self.assertTrue(line.endswith("."), line)
            line.encode("utf-8")  # must be encodable as UTF-8

    def test_winner_is_unique_top_score(self):
        ranked = sorted(main.CANDIDATES, key=lambda c: main.score(c[1]),
                        reverse=True)
        self.assertGreater(main.score(ranked[0][1]),
                           main.score(ranked[1][1]))
        self.assertEqual(main.choose(), ranked[0][0])

    def test_winner_is_on_topic_and_smug(self):
        line = main.choose()
        self.assertIn("5 A.M.", line)
        self.assertNotIn("snooze", line.lower())

    def test_write_entry_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = os.path.join(tmp, "nested", "entry.txt")
            line = main.write_entry(path)
            with open(path, encoding="utf-8") as fh:
                written = fh.read()
            self.assertEqual(written, line + "\n")
            self.assertTrue(1 <= len(written.strip()) <= 140)


if __name__ == "__main__":
    unittest.main()
