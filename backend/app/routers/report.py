from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from app.dependencies import get_db

from app.schemas.report import *

from app.crud.report import *

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.post("/", response_model=ReportResponse)

def create(report: ReportCreate,
           db: Session = Depends(get_db)):

    return create_report(db, report)


@router.get("/")

def read_all(db: Session = Depends(get_db)):

    return get_reports(db)


@router.get("/{id}")

def read(id: int,
         db: Session = Depends(get_db)):

    return get_report(db, id)


@router.delete("/{id}")

def delete(id: int,
           db: Session = Depends(get_db)):

    return delete_report(db, id)