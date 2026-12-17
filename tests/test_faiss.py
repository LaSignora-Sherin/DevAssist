
import unittest
import numpy as np
from pathlib import Path
import sys

sys.path.append(
    str(Path(__file__).resolve().parent.parent / "src")
)

from build_faiss import build_faiss_index


class TestFAISS(unittest.TestCase):

    def test_build_faiss_index(self):

        embeddings = np.array([
            [0.1, 0.2, 0.3],
            [0.4, 0.5, 0.6],
            [0.7, 0.8, 0.9]
        ])

        index = build_faiss_index(embeddings)

        self.assertEqual(index.ntotal, 3)

        self.assertEqual(index.d, 3)

    def test_faiss_search(self):

        embeddings = np.array([
            [1.0, 0.0, 0.0],
            [0.0, 1.0, 0.0],
            [0.0, 0.0, 1.0]
        ], dtype="float32")

        index = build_faiss_index(embeddings)

        query = np.array([
            [1.0, 0.0, 0.0]
        ], dtype="float32")

        distances, indices = index.search(query, 1)

        self.assertEqual(indices[0][0], 0)

        self.assertAlmostEqual(
            distances[0][0],
            0.0
        )


if __name__ == "__main__":
    unittest.main()
