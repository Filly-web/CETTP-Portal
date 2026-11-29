"""Regression tests for EFD verification-code normalisation and ambiguity handling."""
import unittest
from app import normalise_efd_code

class EFDCodeNormalisationTests(unittest.TestCase):
    def test_removes_aims_time_suffix(self):
        self.assertEqual(normalise_efd_code("1NH61B2739_233228"), "1NH61B2739")

    def test_preserves_unsuffixed_tra_code(self):
        self.assertEqual(normalise_efd_code("ABC123"), "ABC123")

    def test_case_and_outer_whitespace(self):
        self.assertEqual(normalise_efd_code("  abc123_120530  "), "ABC123")

    def test_only_splits_at_first_underscore(self):
        self.assertEqual(normalise_efd_code("abc123_120530_extra"), "ABC123")

    def test_null_and_blank(self):
        self.assertEqual(normalise_efd_code(None), "")
        self.assertEqual(normalise_efd_code("   "), "")

    def test_does_not_remove_internal_characters(self):
        self.assertEqual(normalise_efd_code("AB-C_120530"), "AB-C")

if __name__ == "__main__":
    unittest.main()
