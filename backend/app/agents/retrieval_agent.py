from app.services.retrieval_service import RetrievalService


class RetrievalAgent:
    """
    Agent responsible for retrieving relevant
    research paper chunks for a user query.
    """

    def __init__(self):
        self.retrieval_service = RetrievalService()

    def retrieve(self, query: str, top_k: int = 5):
        """
        Retrieve the most relevant paper chunks
        for the given research query.
        """

        if not query or not query.strip():
            raise ValueError("Query cannot be empty.")

        query = query.strip()

        results = self.retrieval_service.search(
            query=query,
            top_k=top_k
        )

        return results
