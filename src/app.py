
import os
import streamlit as st

from pathlib import Path
from io import BytesIO
from dotenv import load_dotenv
from pypdf import PdfReader

from extract_text import extract_documents
from chunk_text import create_chunks
from create_embeddings import create_embeddings
from build_faiss import build_faiss_index
from search_faiss import search_faiss
from generate_answer import generate_answer

# ---------------------------------
# 1. Project configuration
# ---------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent

DOCUMENTS_DIR = BASE_DIR / "documents"

load_dotenv(BASE_DIR / ".env")

api_key = os.getenv("GROQ_API_KEY")

DISTANCE_THRESHOLD = 1.5
TOP_K = 3


# ---------------------------------
# 2. Load RAG pipeline
# ---------------------------------

@st.cache_resource
def load_rag_pipeline():

    documents = extract_documents(DOCUMENTS_DIR)

    if not documents:
        raise ValueError("No PDF documents found.")

    all_chunks = create_chunks(documents)

    if not all_chunks:
        raise ValueError("No readable text found in documents.")

    model, embeddings = create_embeddings(all_chunks)

    index = build_faiss_index(embeddings)

    return model, index, all_chunks


# ---------------------------------
# 3. Streamlit configuration
# ---------------------------------

st.set_page_config(
    page_title="DevAssist",
    page_icon="🤖",
    layout="centered"
)

st.title("🤖 DevAssist")

st.write(
    "Your AI-powered IT Knowledge Base Assistant."
)


# ---------------------------------
# 4. Display saved success messages
# ---------------------------------

if "upload_success" in st.session_state:

    st.success(
        st.session_state.pop("upload_success")
    )


if "delete_success" in st.session_state:

    st.success(
        st.session_state.pop("delete_success")
    )


st.divider()


# ---------------------------------
# 5. Load knowledge base
# ---------------------------------

try:

    with st.spinner("Loading knowledge base..."):

        model, index, all_chunks = load_rag_pipeline()

    st.success(
        f"Knowledge base ready! "
        f"{len(all_chunks)} chunks loaded."
    )

except Exception as e:

    print("Knowledge base error:", e)

    st.error(
        "Unable to load the knowledge base. "
        "Please check your PDF documents."
    )

    st.stop()


# ---------------------------------
# 6. PDF upload and validation
# ---------------------------------

st.subheader("📄 Upload Documents")

uploaded_file = st.file_uploader(
    "Choose a technical PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Save PDF"):

        DOCUMENTS_DIR.mkdir(
            parents=True,
            exist_ok=True
        )

        filename = Path(uploaded_file.name).name

        save_path = DOCUMENTS_DIR / filename

        if save_path.exists():

            st.warning(
                "This file already exists."
            )

        else:

            try:

                pdf_bytes = uploaded_file.getvalue()

                reader = PdfReader(
                    BytesIO(pdf_bytes)
                )

                if len(reader.pages) == 0:

                    st.error(
                        "Invalid PDF. The document has no pages."
                    )

                else:

                    extracted_text = ""

                    for page in reader.pages:

                        page_text = page.extract_text()

                        if page_text:
                            extracted_text += page_text

                    if not extracted_text.strip():

                        st.error(
                            "This PDF contains no extractable text."
                        )

                    else:

                        with open(save_path, "wb") as file:

                            file.write(pdf_bytes)

                        st.session_state["upload_success"] = (
                            f"{filename} saved successfully!"
                        )

                        st.cache_resource.clear()

                        st.rerun()

            except Exception as e:

                print("PDF upload error:", e)

                st.error(
                    "Invalid PDF file. "
                    "Please upload a valid PDF document."
                )


st.divider()


# ---------------------------------
# 7. Display uploaded documents
# ---------------------------------

st.subheader("📚 Uploaded Documents")

DOCUMENTS_DIR.mkdir(
    parents=True,
    exist_ok=True
)

pdf_files = sorted(
    DOCUMENTS_DIR.glob("*.pdf")
)

if pdf_files:

    for pdf in pdf_files:

        st.write("📄", pdf.name)

else:

    st.info(
        "No PDF documents uploaded yet."
    )


st.divider()


# ---------------------------------
# 8. Delete uploaded documents
# ---------------------------------

st.subheader("🗑️ Delete Document")

if pdf_files:

    selected_pdf = st.selectbox(
        "Select a document to delete:",
        [pdf.name for pdf in pdf_files]
    )

    confirm_delete = st.checkbox(
        "I confirm that I want to delete this document."
    )

    if st.button("Delete PDF"):

        if confirm_delete:

            delete_path = DOCUMENTS_DIR / selected_pdf

            try:

                if delete_path.exists():

                    delete_path.unlink()

                    st.session_state["delete_success"] = (
                        f"{selected_pdf} deleted successfully!"
                    )

                    st.cache_resource.clear()

                    st.rerun()

                else:

                    st.warning(
                        "The selected document no longer exists."
                    )

            except Exception as e:

                print("PDF deletion error:", e)

                st.error(
                    "Unable to delete the document. "
                    "Please try again."
                )

        else:

            st.warning(
                "Please confirm before deleting."
            )

else:

    st.info(
        "There are no documents available to delete."
    )


st.divider()


# ---------------------------------
# 9. Question input
# ---------------------------------

question = st.text_input(
    "Ask a technical question:",
    placeholder="Example: What does a 404 error mean?"
)


# ---------------------------------
# 10. Ask DevAssist
# ---------------------------------

if st.button("Ask DevAssist", type="primary"):

    if not question.strip():

        st.warning(
            "Please enter a question."
        )

    elif not api_key:

        st.error(
            "Groq API key not found. Check your .env file."
        )

    else:

        try:

            with st.spinner("Searching technical documents..."):

                # Convert question into embedding

                # Search FAISS using reusable function

                retrieved_results = search_faiss(
                    question,
                    model,
                    index,
                    all_chunks,
                    top_k=TOP_K
                )

                st.subheader("Retrieval distances")

                st.write([
                    round(result["distance"], 4)
                    for result in retrieved_results
                ])

                # Retrieve relevant chunks

                matched_chunks = []

                for result in retrieved_results:

                    if result["distance"] <= DISTANCE_THRESHOLD:

                        matched_chunks.append({
                            "source": result["source"],
                            "text": result["text"]
                        })
                                # Display retrieved content

                st.subheader("Retrieved document content")

                if matched_chunks:

                    for chunk in matched_chunks:

                        with st.expander(chunk["source"]):

                            st.write(chunk["text"])

                else:

                    st.info(
                        "No document chunks passed the relevance threshold."
                    )

                # Handle no matching documents

                if not matched_chunks:

                    st.subheader("DevAssist Answer")

                    st.warning(
                        "Information not found in the available documents."
                    )

                else:

                    # Prepare context

                    context = ""

                    sources = []

                    for chunk in matched_chunks:

                        context += (
                            f"\nSource: {chunk['source']}\n"
                            f"Content: {chunk['text']}\n"
                        )

                        if chunk["source"] not in sources:

                            sources.append(
                                chunk["source"]
                            )

                    # Connect to Groq

                    # Generate answer using reusable function

                    answer = generate_answer(
                    question,
                    context
                    )
                    # Display answer

                    st.subheader("DevAssist Answer")

                    st.write(answer)

                    # Display sources

                    st.subheader("Source Documents")

                    for source in sources:

                        st.write("📄", source)

        except Exception as e:

            print("DevAssist error:", e)

            st.error(
                "Something went wrong while processing "
                "your question. Please try again."
            )
