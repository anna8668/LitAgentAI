from utils.api import post
from utils.constants import API_BASE_URL


SEARCH_ENDPOINT = f"{API_BASE_URL}/search/"


def search_papers(query: str, top_k: int = 5):
    """
    Search research papers using the backend
    Retrieval + Ranking pipeline.
    """

    if not query or not query.strip():
        raise ValueError("Search query cannot be empty.")

    return post(
        SEARCH_ENDPOINT,
        {
            "query": query.strip(),
            "top_k": top_k
        },
        timeout=60
    )