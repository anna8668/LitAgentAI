from app.agents.ranking_agent import RankingAgent


class RankingService:
    """
    Service responsible for ranking papers
    returned by the Retrieval Agent.
    """

    def __init__(self):
        self.ranking_agent = RankingAgent()

    def rank(self, retrieved_chunks: list[dict], top_k: int = 5):
        """
        Rank retrieved paper chunks and return
        ranked papers.
        """

        return self.ranking_agent.rank(
            retrieved_chunks=retrieved_chunks,
            top_k=top_k
        )