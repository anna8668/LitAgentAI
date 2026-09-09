from sqlalchemy.orm import Session

from app.models.generated_report import GeneratedReport


def create_report(
    db: Session,
    query: str,
    top_k: int,
    comparison_text: str,
    conflict_text: str,
    papers: list
):
    """
    Save a generated report to the database.
    """

    report = GeneratedReport(
        query=query,
        top_k=top_k,
        comparison_text=comparison_text,
        conflict_text=conflict_text,
        papers=papers
    )

    db.add(report)
    db.commit()
    db.refresh(report)

    return report


def get_all_reports(db: Session):
    """
    Fetch all saved reports, most recent first.
    """

    return (
        db.query(GeneratedReport)
        .order_by(GeneratedReport.created_at.desc())
        .all()
    )


def get_report_by_id(db: Session, report_id: int):
    """
    Fetch a single report by its ID.
    """

    return (
        db.query(GeneratedReport)
        .filter(GeneratedReport.id == report_id)
        .first()
    )
