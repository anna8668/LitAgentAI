from fastapi import APIRouter, HTTPException

from app.agents.retrieval_agent import RetrievalAgent
from app.services.ranking_service import RankingService
from app.schemas.search_query import SearchQuery


router = APIRouter()


@router.post("/")
def search_papers(request: SearchQuery):
    try:
        retrieval_agent = RetrievalAgent()
        ranking_service = RankingService()

        retrieved_chunks = retrieval_agent.retrieve(
            query=request.query,
            top_k=request.top_k
        )

        ranked_papers = ranking_service.rank(
            retrieved_chunks=retrieved_chunks,
            top_k=request.top_k
        )

        return {
            "query": request.query,
            "results": ranked_papers
        }

    except ValueError as e:
        raise HTTPException(
            status_code=400,
            detail=str(e)
        )

    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail=str(e)
        )