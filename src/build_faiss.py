import faiss
import numpy as np


def build_faiss_index(embeddings):

    vectors = np.asarray(embeddings, dtype="float32")

    dimension = vectors.shape[1]

    index = faiss.IndexFlatL2(dimension)

    index.add(vectors)

    return index