import unittest
from pathlib import Path

import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from extract_text import extract_documents


class TestPDFExtraction(unittest.TestCase):

    def test_extract_documents(self):

        documents_dir = (
            Path(__file__).resolve().parent.parent
            / "documents"
        )

        documents = extract_documents(documents_dir)
        self.assertTrue(
    any(text.strip() for text in documents.values())
)
        self.assertGreater(
            len(documents),
            0
        )
        self.assertIsInstance(documents, dict)


if __name__ == "__main__":
    unittest.main()