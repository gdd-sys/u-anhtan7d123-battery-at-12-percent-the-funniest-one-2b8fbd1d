import os
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import main


class BatteryExcuseTest(unittest.TestCase):
    def test_entry_exact_and_within_gate(self):
        self.assertEqual(
            main.ENTRY,
            "I didn't run out at 12% \u2014 I quit after you used me as a "
            "flashlight to find the charger you were holding.",
        )
        self.assertEqual(len(main.ENTRY), 104)
        self.assertLessEqual(len(main.ENTRY), 140)
        self.assertEqual(main.validate(main.ENTRY), main.ENTRY)

    def test_beats_and_punchline(self):
        self.assertEqual(main.audit(main.ENTRY), main.ENTRY)
        for beat in ("12%", "I quit", "flashlight", "charger"):
            self.assertIn(beat, main.ENTRY)
        self.assertTrue(main.ENTRY.endswith("holding."))

    def test_rejects_bad_variants(self):
        for bad in ("", "   ", "x" * 141, "two\nlines", " padded ",
                    '"quoted"'):
            with self.assertRaises(ValueError):
                main.validate(bad)

    def test_write_readback_round_trip(self):
        with tempfile.TemporaryDirectory() as tmp:
            os.environ["MAKEFUN_OUTPUT_DIR"] = tmp
            try:
                self.assertEqual(main.main(), 0)
                with open(os.path.join(tmp, "entry.txt"),
                          encoding="utf-8") as handle:
                    self.assertEqual(handle.read(), main.ENTRY)
            finally:
                del os.environ["MAKEFUN_OUTPUT_DIR"]


if __name__ == "__main__":
    unittest.main()
