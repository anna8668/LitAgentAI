from collections import defaultdict


class RankingAgent:
    """
    Agent responsible for ranking retrieved research papers
    based on their relevance to the user's query.
    """

    def rank(self, retrieved_chunks: list[dict], top_k: int = 5):
        """
        Rank research papers using the similarity scores
        returned by the Retriever Agent.

        Multiple chunks belonging to the same paper are
        grouped together, and the highest similarity score
        is used as the paper's relevance score.
        """

        if not retrieved_chunks:
            return []

        if top_k <= 0:
            raise ValueError("top_k must be greater than 0.")

        papers = defaultdict(list)

        # Group retrieved chunks by paper
        for chunk in retrieved_chunks:
            file_name = chunk.get("file_name")

            if not file_name:
                continue

            papers[file_name].append(chunk)

        ranked_papers = []

        # Calculate paper-level relevance
        for file_name, chunks in papers.items():

            best_chunk = max(
                chunks,
                key=lambda chunk: chunk.get("score", 0.0)
            )

            relevance_score = best_chunk.get("score", 0.0)

            ranked_papers.append({
                "file_name": file_name,
                "relevance_score": float(relevance_score),
                "chunks": chunks
            })

        # Highest relevance first
        ranked_papers.sort(
            key=lambda paper: paper["relevance_score"],
            reverse=True
        )

        # Assign ranking position
        for rank, paper in enumerate(
            ranked_papers[:top_k],
            start=1
        ):
            paper["rank"] = rank

        return ranked_papers[:top_k]