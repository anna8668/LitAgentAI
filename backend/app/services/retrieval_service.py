from app.services.embedding_service import EmbeddingService
from app.services.vector_store import VectorStore


class RetrievalService:
    def __init__(self):
        self.embedding_service = EmbeddingService()
        self.vector_store = VectorStore()

    def load_index(self):
        """
        Load the existing FAISS index and metadata.
        """
        self.vector_store.load()

    def search(self, query: str, top_k: int = 5):
        """
        Convert the user query into an embedding
        and search the FAISS vector store.
        """

        if self.vector_store.index is None:
            self.vector_store.load()

        query_embedding = self.embedding_service.embed_query(query)


        retrieval_k = max(top_k * 4, 20)

        results = self.vector_store.search(
            query_embedding,
            top_k=retrieval_k
        )
        # results = self.vector_store.search(
        #     query_embedding,
        #     top_k=top_k
        # )

        return results