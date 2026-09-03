from fastapi import APIRouter, HTTPException

from app.agents.retrieval_agent import RetrievalAgent
from app.agents.comparison_agent import ComparisonAgent
from app.services.ranking_service import RankingService
from app.schemas.search_query import SearchQuery


router = APIRouter()


@router.post("/")
def search_papers(request: SearchQuery):
    try:
        # Create agents/services
        retrieval_agent = RetrievalAgent()
        ranking_service = RankingService()
        comparison_agent = ComparisonAgent()

        # Step 1: Retrieve relevant chunks
        retrieved_chunks = retrieval_agent.retrieve(
            query=request.query,
            top_k=request.top_k
        )

        # Step 2: Rank the retrieved papers
        ranked_papers = ranking_service.rank(
            retrieved_chunks=retrieved_chunks,
            top_k=request.top_k
        )

        # Step 3: Compare papers and detect conflicts
        comparison_result = comparison_agent.compare(
            ranked_papers
        )

        # Return ranking, comparison and conflict results
        return {
            "query": request.query,
            "results": ranked_papers,
            "comparison": comparison_result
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