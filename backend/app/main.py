from fastapi import FastAPI

from app.routers.user import router as user_router

<<<<<<< HEAD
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
=======
from app.models.report import Report
from app.models.user import User          # added

from app.routers.report import router
from app.routers.auth import router as auth_router   # added

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
app.include_router(auth_router)           # added
>>>>>>> origin/feature/forgot-password
