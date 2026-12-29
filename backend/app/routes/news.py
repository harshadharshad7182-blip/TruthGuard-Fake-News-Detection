
from fastapi import APIRouter, HTTPException

from app.schemas.news import (
    NewsAnalysisRequest,
    NewsAnalysisResponse
)

from app.services.groq_service import client


router = APIRouter(
    prefix="/news",
    tags=["News Detection"]
)


@router.post("/analyse", response_model=NewsAnalysisResponse)
def analyse_news(news: NewsAnalysisRequest):

    try:
        response = client.chat.completions.create(
            model="openai/gpt-oss-20b",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a news analysis assistant. "
                        "Analyse the headline and content for possible "
                        "misinformation warning signs. Never declare news "
                        "definitely true or fake. Return an indicative "
                        "assessment only.\n"
                        "Use exactly this format:\n"
                        "Prediction: Suspicious or Needs Verification\n"
                        "Confidence: a number from 0 to 100\n"
                        "Explanation: a short explanation."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Headline: {news.headline}\n"
                        f"Content: {news.content}"
                    )
                }
            ]
        )

        result = response.choices[0].message.content

        lines = result.strip().split("\n")

        prediction = lines[0].replace("Prediction:", "").strip()
        confidence = float(
            lines[1].replace("Confidence:", "").replace("%", "").strip()
        )
        explanation = lines[2].replace("Explanation:", "").strip()

        return {
            "headline": news.headline,
            "prediction": prediction,
            "confidence": confidence,
            "explanation": explanation
        }

    except Exception as error:
        raise HTTPException(
            status_code=500,
            detail=f"News analysis failed: {str(error)}"
        )
