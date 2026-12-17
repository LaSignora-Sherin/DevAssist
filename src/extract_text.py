
from pathlib import Path
from pypdf import PdfReader


def extract_documents(documents_dir):

    documents = {}

    for pdf_file in Path(documents_dir).glob("*.pdf"):

        reader = PdfReader(pdf_file)

        extracted_text = ""

        for page in reader.pages:

            text = page.extract_text()

            if text:
                extracted_text += text + "\n"

        documents[pdf_file.name] = extracted_text

    return documents
