def chunk_documents(
    documents: list[dict],
    chunk_size: int = 1000,
    overlap: int = 150
):
    """
    Split page-level documents into overlapping text chunks.

    Each chunk keeps its source filename and page number.
    """

    chunks = []

    for document in documents:
        text = document["text"]

        start = 0

        while start < len(text):
            end = start + chunk_size

            chunk_text = text[start:end].strip()

            if chunk_text:
                chunks.append({
                    "chunk_id": len(chunks),
                    "file_name": document["file_name"],
                    "page": document["page"],
                    "text": chunk_text
                })

            if end >= len(text):
                break

            start = end - overlap

    return chunks