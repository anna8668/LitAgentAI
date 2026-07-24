from sqlalchemy.orm import Session

from app.models.report import Report


def create_report(db: Session, report):

    db_report = Report(**report.model_dump())

    db.add(db_report)

    db.commit()

    db.refresh(db_report)

    return db_report


def get_reports(db: Session):

    return db.query(Report).all()


def get_report(db: Session, report_id: int):

    return db.query(Report).filter(
        Report.id == report_id
    ).first()


def delete_report(db: Session, report_id: int):

    report = get_report(db, report_id)

    if report:

        db.delete(report)

        db.commit()

    return report