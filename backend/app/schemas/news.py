
from pydantic import BaseModel


class NewsAnalysisRequest(BaseModel):

    headline: str

    content: str


class NewsAnalysisResponse(BaseModel):

    headline: str

    prediction: str

    confidence: float

    explanation: str
