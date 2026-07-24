from fastapi import FastAPI

from app.database import Base
from app.database import engine

from app.models.report import Report

from app.routers.report import router

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)