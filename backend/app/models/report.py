
from sqlalchemy import Column, Integer, String, Text, DateTime
from sqlalchemy.sql import func

from app.database.database import Base


class Report(Base):

    __tablename__ = "reports"

    id = Column(Integer, primary_key=True, index=True)

    reporter_name = Column(String, nullable=False)

    news_headline = Column(String, nullable=False)

    news_url = Column(String, nullable=True)

    news_platform = Column(String, nullable=False)

    report_reason = Column(Text, nullable=False)

    status = Column(String, default="Pending")

    created_at = Column(DateTime(timezone=True), server_default=func.now())
