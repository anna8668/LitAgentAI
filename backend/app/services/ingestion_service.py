from app.services.document_loader import load_pdfs
from app.services.chunking_service import chunk_documents
from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


class IngestionService:
    def __init__(self, papers_path: str):
        self.papers_path = papers_path
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def ingest(self):
        """
        Complete local document ingestion pipeline.

        PDFs
        -> text extraction
        -> chunking
        -> embeddings
        -> FAISS index
        """

        documents = load_pdfs(self.papers_path)

        if not documents:
            raise ValueError(
                "No PDF documents found."
            )

        chunks = chunk_documents(documents)

        if not chunks:
            raise ValueError(
                "No text chunks were created."
            )

        texts = [
            chunk["text"]
            for chunk in chunks
        ]

        embeddings = self.embedding_service.embed_documents(
            texts
        )

        self.vector_store.build(
            embeddings,
            chunks
        )

        self.vector_store.save()

        return {
            "documents": len(documents),
            "chunks": len(chunks)
        }