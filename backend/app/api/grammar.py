from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.models import GrammarLesson

router = APIRouter(prefix="/api/grammar", tags=["grammar"])


@router.get("/lessons")
def lessons(section: str | None = None, db: Session = Depends(get_db)):
    stmt = select(GrammarLesson)
    if section:
        stmt = stmt.where(GrammarLesson.section == section)
    return [
        {
            "id": l.id,
            "title": l.title,
            "section": l.section,
            "explanation": l.explanation,
            "examples": l.examples,
            "exercises": l.exercises,
        }
        for l in db.scalars(stmt)
    ]
