
import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from search_faiss import search_faiss
from build_faiss import build_faiss_index


class TestFAISSSearch(unittest.TestCase):

    def test_search_faiss(self):

        # Sample document chunks
        all_chunks = [
            {
                "source": "python_guide.pdf",
                "text": "Python installation instructions."
            },
            {
                "source": "database_guide.pdf",
                "text": "Database connection troubleshooting."
            }
        ]

        # Sample embeddings
        embeddings = np.array([
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0]
        ], dtype="float32")

        # Create FAISS index
        index = build_faiss_index(embeddings)

        # Fake model to avoid loading the real embedding model
        class FakeModel:

            def encode(self, questions):
                return np.array([
                    [1.0, 0.0, 0.0]
                ], dtype="float32")

        model = FakeModel()

        # Search
        results = search_faiss(
            "How to install Python?",
            model,
            index,
            all_chunks,
            top_k=1
        )

        # Verify results
        self.assertEqual(len(results), 1)

        self.assertEqual(
            results[0]["source"],
            "python_guide.pdf"
        )

        self.assertEqual(
            results[0]["text"],
            "Python installation instructions."
        )


if __name__ == "__main__":
    unittest.main()
