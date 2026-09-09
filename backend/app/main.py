from fastapi import FastAPI
from app.routers.user import router as user_router
from app.routers.auth import router as auth_router
from app.routers.search_query import router as search_router
from app.routers.paper_summary import router as paper_summary_router
from app.routers.generated_report import router as generated_report_router

app = FastAPI(
    title="LitAgentAI Backend",
    description="Backend APIs for Research Paper Recommendation System",
    version="1.0.0"
)

app.include_router(
    search_router,
    prefix="/search",
    tags=["Search"]
)

app.include_router(
    user_router,
    prefix="/users",
    tags=["Users"]
)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Auth"]
)

app.include_router(
    paper_summary_router,
    prefix="/papers",
    tags=["Paper Summary"]
)

app.include_router(
    generated_report_router,
    tags=["Reports"]
)

