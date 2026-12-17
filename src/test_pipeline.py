from pathlib import Path

from extract_text import extract_documents
from chunk_text import create_chunks
from create_embeddings import create_embeddings
from build_faiss import build_faiss_index


BASE_DIR = Path(__file__).resolve().parent.parent
DOCUMENTS_DIR = BASE_DIR / "documents"

# Step 1: Extract PDF text
documents = extract_documents(DOCUMENTS_DIR)

print("Documents extracted:", len(documents))

# Step 2: Create chunks
all_chunks = create_chunks(documents)

print("Total chunks:", len(all_chunks))

# Step 3: Create embeddings
model, embeddings = create_embeddings(all_chunks)

print("Embedding shape:", embeddings.shape)

# Step 4: Build FAISS index
index = build_faiss_index(embeddings)

print("FAISS vectors stored:", index.ntotal)