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


def create_short_url(db: Session, original_url: str):

    while True:

        short_code = generate_short_code()

        existing = (
            db.query(URL)
            .filter(URL.short_code == short_code)
            .first()
        )

        if not existing:
            break

    new_url = URL(
        original_url=original_url,
        short_code=short_code
    )

    db.add(new_url)
    db.commit()
    db.refresh(new_url)

    return new_url