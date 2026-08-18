from pathlib import Path
from pypdf import PdfReader


def load_pdfs(folder_path: str):
    """
    Load all PDF files from a local folder.

    Returns one dictionary per page with:
    - file_name
    - page
    - text
    """

    documents = []

    folder = Path(folder_path)

    for pdf_file in folder.glob("*.pdf"):
        reader = PdfReader(str(pdf_file))

        for page_number, page in enumerate(reader.pages, start=1):
            text = page.extract_text()

            if text and text.strip():
                documents.append({
                    "file_name": pdf_file.name,
                    "page": page_number,
                    "text": text.strip()
                })

    return documents
