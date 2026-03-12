from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.models import User, UserWord, VocabularyWord
from app.schemas.schemas import UserWordIn, VocabOut

router = APIRouter(prefix="/api/vocab", tags=["vocab"])


@router.get("/words", response_model=list[VocabOut])
def list_words(
    q: str | None = None,
    category: str | None = None,
    difficulty: str | None = None,
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    stmt = select(VocabularyWord)
    if q:
        stmt = stmt.where((VocabularyWord.kazakh_word.ilike(f"%{q}%")) | (VocabularyWord.uzbek_translation.ilike(f"%{q}%")))
    if category:
        stmt = stmt.where(VocabularyWord.category == category)
    if difficulty:
        stmt = stmt.where(VocabularyWord.difficulty_level == difficulty)
    stmt = stmt.limit(limit).offset(offset)
    return list(db.scalars(stmt))


@router.post("/user-words")
def add_user_word(payload: UserWordIn, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    item = UserWord(user_id=current_user.id, **payload.model_dump())
    db.add(item)
    db.commit()
    return {"message": "Word suggestion saved for moderation"}
