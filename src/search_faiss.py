
import numpy as np


def search_faiss(question, model, index, all_chunks, top_k=3):

    # Convert question into an embedding
    question_embedding = model.encode([question])

    # Convert to FAISS-compatible format
    query_vector = np.array(
        question_embedding,
        dtype="float32"
    )

    # Search for the closest vectors
    distances, indices = index.search(
        query_vector,
        top_k
    )

    # Collect relevant results
    results = []

    for i, idx in enumerate(indices[0]):

        if idx == -1:
            continue

        results.append({
            "source": all_chunks[idx]["source"],
            "distance": float(distances[0][i]),
            "text": all_chunks[idx]["text"]
        })

    return results
