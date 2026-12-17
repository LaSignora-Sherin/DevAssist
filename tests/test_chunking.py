import unittest
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from chunk_text import create_chunks


class TestChunking(unittest.TestCase):

    def test_create_chunks(self):

        documents = {
            "sample.pdf": "Python is easy to learn. " * 50
        }

        chunks = create_chunks(documents)

        self.assertGreater(len(chunks), 0)
        self.assertEqual(chunks[0]["source"], "sample.pdf")
        self.assertEqual(len(chunks), 3)
if __name__ == "__main__":
    unittest.main()