
from fastapi import FastAPI

from app.database.database import engine, Base

# Import database models
from app.models.user import User
from app.models.report import Report

# Import API routers
from app.routes.users import router as users_router
from app.routes.reports import router as reports_router
from app.routes.news import router as news_router


# Create database tables
Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="TruthGuard API",
    description="Fake News Detection and Media Literacy Platform",
    version="1.0.0"
)


# Register API routes
app.include_router(users_router)
app.include_router(reports_router)
app.include_router(news_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to TruthGuard API!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }
