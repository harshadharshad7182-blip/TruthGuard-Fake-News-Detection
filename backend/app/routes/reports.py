from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.models.report import Report
from app.schemas.report import ReportCreate, ReportResponse


router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.post("/", response_model=ReportResponse)
def create_report(report: ReportCreate, db: Session = Depends(get_db)):

    new_report = Report(
        reporter_name=report.reporter_name,
        news_headline=report.news_headline,
        news_url=str(report.news_url) if report.news_url else None,
        news_platform=report.news_platform,
        report_reason=report.report_reason
    )

    db.add(new_report)
    db.commit()
    db.refresh(new_report)

    return new_report