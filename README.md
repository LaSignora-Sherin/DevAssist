# DevAssist – AI-powered IT Knowledge Base Assistant

## Project Description
DevAssist is an AI-powered chatbot that searches technical documentation and provides answers to developer questions.

## Target Users
- Developers
- Software Testers
- IT Support Teams

## Document Categories
- Python Environment Setup Guide
- API Troubleshooting Guide
- Software Testing Guide
- Database Troubleshooting Guide
- Git and GitHub Guide

## Technologies
- Python
- Sentence Transformers
- FAISS
- Groq API
- Streamlit
- PyPDF

## Main Features
- PDF text extraction
- Text chunking and embeddings
- Semantic search
- AI-generated answers
- Document references


## Installation and Setup

### 1. Clone the Repository
```bash
git clone <your-github-repository-url>
cd DevAssist
```

### 2. Create a Virtual Environment
```bash
python -m venv .venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**
```powershell
.\.venv\Scripts\Activate.ps1
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
```

Replace the placeholder with your own API key. Never upload `.env` to GitHub.

## Running the Application

Start DevAssist using:

```bash
streamlit run src/app.py
```

The application will open in your default browser.

## Running Automated Tests

Run the following command from the project root:

```bash
python -m unittest discover -s tests -v
```

This runs the automated tests for:
- PDF extraction
- Text chunking
- Embedding creation
- FAISS index creation and search
- LLM answer generation


## Project Structure

```text
DevAssist/
│
├── documents/          # Technical PDF documents
├── sample_data/        # Sample project data
├── src/                # Application source code
│   ├── app.py
│   ├── extract_text.py
│   ├── chunk_text.py
│   ├── create_embeddings.py
│   ├── build_faiss.py
│   ├── search_faiss.py
│   └── generate_answer.py
│
├── tests/              # Automated test files
├── .env                # API key configuration (not committed)
├── .gitignore
├── README.md
└── requirements.txt
```

## Limitations
- Currently supports text-based PDF documents.
- Answers depend on the information available in the uploaded documents.
- Requires an active internet connection for Groq API answer generation.
- Response quality depends on document quality and retrieval accuracy.

## Future Improvements
- Support additional document formats such as DOCX and TXT.
- Improve document retrieval accuracy.
- Add user authentication.
- Support multiple knowledge bases.
- Improve the user interface and document management.

## How DevAssist Works

1. Upload technical PDF documents.
2. Extract text from the PDFs.
3. Divide extracted text into smaller chunks.
4. Convert text chunks into numerical embeddings.
5. Store embeddings in a FAISS index.
6. Search for relevant chunks based on the user's question.
7. Send retrieved context to the Groq API.
8. Generate an answer with relevant document references.

If relevant information is unavailable, DevAssist informs the user that the information was not found in the available documents.