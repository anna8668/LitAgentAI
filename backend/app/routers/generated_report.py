from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.dependencies import get_db
from app.schemas.generated_report import ReportRequest
from app.services.report_service import ReportService
from app.crud.generated_report import get_all_reports, get_report_by_id

router = APIRouter(prefix="/reports", tags=["reports"])


@router.post("/generate")
def generate_report(
    request: ReportRequest,
    db: Session = Depends(get_db),
):
    try:
        report_service = ReportService()

        report = report_service.generate(
            db=db,
            query=request.query,
            top_k=request.top_k
        )

        return {
            "id": report.id,
            "query": report.query,
            "top_k": report.top_k,
            "comparison": report.comparison_text,
            "conflict": report.conflict_text,
            "papers": report.papers,
            "created_at": report.created_at,
        }

    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


@router.get("/")
def list_reports(db: Session = Depends(get_db)):
    reports = get_all_reports(db)

    return [
        {
            "id": r.id,
            "query": r.query,
            "top_k": r.top_k,
            "comparison": r.comparison_text,
            "conflict": r.conflict_text,
            "papers": r.papers,
            "created_at": r.created_at,
        }
        for r in reports
    ]


@router.get("/{report_id}")
def get_report(report_id: int, db: Session = Depends(get_db)):
    report = get_report_by_id(db, report_id)

    if not report:
        raise HTTPException(status_code=404, detail="Report not found.")

    return {
        "id": report.id,
        "query": report.query,
        "top_k": report.top_k,
        "comparison": report.comparison_text,
        "conflict": report.conflict_text,
        "papers": report.papers,
        "created_at": report.created_at,
    }
