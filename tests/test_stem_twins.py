import unittest
from stem_twins import normalized_stem

class Tests(unittest.TestCase):
    def test_copy_suffixes(self):
        self.assertEqual(normalized_stem("Report (2).pdf"), "report")
        self.assertEqual(normalized_stem("report-final.docx"), "report")

if __name__ == "__main__":
    unittest.main()
