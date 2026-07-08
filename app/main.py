from fastapi import FastAPI, Depends, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from app.database import test_connection, get_db
from app.schemas import URLCreate, URLResponse
from app.crud import (
    create_short_url,
    get_url_by_short_code,
    get_all_urls,
    delete_url,
    get_url_analytics
)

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
    url.original_url,
    url.custom_code
)


@app.get(
    "/urls",
    response_model=list[URLResponse]
)
def list_urls(
    db: Session = Depends(get_db)
):

    return get_all_urls(db)

@app.delete("/urls/{url_id}")
def remove_url(
    url_id: int,
    db: Session = Depends(get_db)
):

    deleted = delete_url(db, url_id)

    if not deleted:
        raise HTTPException(
            status_code=404,
            detail="URL not found."
        )

    return {
        "message": "URL deleted successfully."
    }

@app.get("/analytics/{short_code}")
def analytics(
    short_code: str,
    db: Session = Depends(get_db)
):

    url = get_url_analytics(db, short_code)

    if not url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found."
        )

    return {
        "original_url": url.original_url,
        "short_code": url.short_code,
        "clicks": url.clicks,
        "created_at": url.created_at
    }

@app.get("/{short_code}")
def redirect_url(
    short_code: str,
    db: Session = Depends(get_db)
):

    url = get_url_by_short_code(
        db,
        short_code
    )

    if not url:
        raise HTTPException(
            status_code=404,
            detail="Short URL not found."
        )

    url.clicks += 1

    db.commit()

    return RedirectResponse(
        url=url.original_url
    )