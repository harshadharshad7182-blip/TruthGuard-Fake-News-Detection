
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
                        "1. Analyse ONLY the supplied headline and article.\n"
                        "2. Never introduce unrelated events or facts.\n"
                        "3. Never invent information.\n"
                        "4. Check whether the headline matches the article.\n"
                        "5. Identify contradictions and misinformation warning signs.\n"
                        "6. If information is insufficient, choose Needs Verification.\n"
                        "7. Never declare news definitely true or fake.\n\n"

                        "CLASSIFICATION:\n"
                        "- Suspicious: Clear contradictions or strong misinformation warning signs.\n"
                        "- Needs Verification: Information appears consistent but cannot be independently verified, or evidence is insufficient.\n\n"

                        "OUTPUT FORMAT:\n"
                        "Prediction: Suspicious or Needs Verification\n"
                        "Explanation: A short explanation based only on the supplied input."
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

        if len(lines) < 2:
            raise ValueError("Invalid AI response format")

        prediction = lines[0].replace("Prediction:", "").strip()

        if prediction not in ["Suspicious", "Needs Verification"]:
            raise ValueError("Invalid prediction returned by AI")

        # Fixed confidence scores
        if prediction == "Suspicious":
            confidence = 90
        else:
            confidence = 70

        explanation = "\n".join(lines[1:]).replace(
            "Explanation:", ""
        ).strip()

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
