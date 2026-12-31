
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
            temperature=0,
            seed=42,

            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are TruthGuard, a news analysis assistant.\n\n"

                        "STRICT RULES:\n"
                        "1. Analyse ONLY the headline and article supplied by the user.\n"
                        "2. Never introduce unrelated headlines, events, satellites, "
                        "people, organisations or facts.\n"
                        "3. Never invent information or claim that you verified "
                        "something externally.\n"
                        "4. Check whether the headline matches the article content.\n"
                        "5. Identify warning signs such as contradictions, "
                        "sensational language and unsupported claims.\n"
                        "6. If the supplied information is insufficient, choose "
                        "Needs Verification.\n"
                        "7. Do not declare news definitely true or fake.\n\n"

                        "CLASSIFICATION:\n"
                        "- Suspicious: Clear contradictions or strong "
                        "misinformation warning signs are present.\n"
                        "- Needs Verification: The information appears consistent "
                        "but cannot be independently verified, or evidence is insufficient.\n\n"

                        "OUTPUT FORMAT (follow exactly):\n"
                        "Prediction: Suspicious or Needs Verification\n"
                        "Confidence: a number from 0 to 100\n"
                        "Explanation: A short explanation based ONLY on the supplied input."
                    )
                },
                {
                    "role": "user",
                    "content": (
                        f"Headline: {news.headline}\n\n"
                        f"Article: {news.content}"
                    )
                }
            ]
        )

        result = response.choices[0].message.content.strip()

        lines = result.split("\n")

        if len(lines) < 3:
            raise ValueError("Invalid AI response format")

        prediction = lines[0].replace("Prediction:", "").strip()

        if prediction not in ["Suspicious", "Needs Verification"]:
            raise ValueError("Invalid prediction returned by AI")

        confidence = float(
            lines[1].replace("Confidence:", "").replace("%", "").strip()
        )

        if not 0 <= confidence <= 100:
            raise ValueError("Invalid confidence value")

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
