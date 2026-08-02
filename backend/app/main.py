from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.models.report import Report
from app.models.user import User          # added

from app.routers.report import router
from app.routers.auth import router as auth_router   # added

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)
app.include_router(auth_router)           # added