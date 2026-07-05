from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session

from app.database import test_connection, get_db
from app.schemas import URLCreate, URLResponse
from app.crud import create_short_url
app = FastAPI(
    title="LinkForge API",
    description="A RESTful URL Shortener API built with FastAPI",
    version="1.0.0"
)
test_connection()

@app.get("/")
def root():
    return {
        "message": "Welcome to LinkForge API 🚀"
    }


@app.get("/health")
def health():
    return {
        "status": "healthy"
    }
@app.post(
    "/shorten",
    response_model=URLResponse
)
def shorten_url(
    url: URLCreate,
    db: Session = Depends(get_db)
):

    return create_short_url(
        db,
        url.original_url
    )