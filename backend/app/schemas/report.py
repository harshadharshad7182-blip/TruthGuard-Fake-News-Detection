
from pydantic import BaseModel, HttpUrl
from typing import Optional


class ReportCreate(BaseModel):

    reporter_name: str

    news_headline: str

    news_url: Optional[HttpUrl] = None

    news_platform: str

    report_reason: str


class ReportResponse(BaseModel):

    id: int

    reporter_name: str

    news_headline: str

    news_url: Optional[str] = None

    news_platform: str

    report_reason: str

    status: str

    model_config = {
        "from_attributes": True
    }
