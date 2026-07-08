import random
import string

from sqlalchemy.orm import Session

from app.models import URL


def generate_short_code(length=6):

    characters = string.ascii_letters + string.digits

    return "".join(
        random.choice(characters)
        for _ in range(length)
    )


def get_url_by_short_code(
    db: Session,
    short_code: str
):

    return (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )


def create_short_url(
    db: Session,
    original_url: str,
    custom_code: str = None
):

    original_url = str(original_url)

    existing = (
        db.query(URL)
        .filter(URL.original_url == original_url)
        .first()
    )

    # Duplicate original URL check
    existing = (
        db.query(URL)
        .filter(URL.original_url == original_url)
        .first()
    )

    if existing:
        return existing

    # Custom short code
    if custom_code:

        existing_code = (
            db.query(URL)
            .filter(URL.short_code == custom_code)
            .first()
        )

        if existing_code:
            raise ValueError("Custom short code already exists.")

        short_code = custom_code

    else:

        while True:

            short_code = generate_short_code()

            existing_code = (
                db.query(URL)
                .filter(URL.short_code == short_code)
                .first()
            )

            if not existing_code:
                break

    new_url = URL(
        original_url=original_url,
        short_code=short_code
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    return new_url


def get_all_urls(db: Session):

    return (
        db.query(URL)
        .order_by(URL.id.desc())
        .all()
    )


def delete_url(db: Session, url_id: int):

    url = (
        db.query(URL)
        .filter(URL.id == url_id)
        .first()
    )

    if not url:
        return None

    db.delete(url)
    db.commit()

    return url


def get_url_analytics(db: Session, short_code: str):

    return (
        db.query(URL)
        .filter(URL.short_code == short_code)
        .first()
    )