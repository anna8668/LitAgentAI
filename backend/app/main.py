from fastapi import FastAPI

from app.routers.user import router as user_router

app = FastAPI(
    title="LitAgentAI Backend",
    description="Backend APIs for Research Paper Recommendation System",
    version="1.0.0"
)

app.include_router(
    user_router,
    prefix="/users",
    tags=["Users"]
)