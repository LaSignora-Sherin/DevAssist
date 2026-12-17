
def create_chunks(documents, chunk_size=500, overlap=50):

    all_chunks = []

    for filename, text in documents.items():

        start = 0

        while start < len(text):

            end = start + chunk_size

            chunk = text[start:end]

            if chunk.strip():

                all_chunks.append({
                    "source": filename,
                    "text": chunk
                })

            start += chunk_size - overlap

    return all_chunks
