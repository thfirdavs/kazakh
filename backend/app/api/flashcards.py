from datetime import datetime, timedelta

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.models import FlashcardReview, User, VocabularyWord
from app.schemas.schemas import FlashcardOut, FlashcardReviewIn, VocabOut
from app.services.gamification import recalculate_level

router = APIRouter(prefix="/api/flashcards", tags=["flashcards"])


@router.get("/review", response_model=list[FlashcardOut])
def review_queue(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    reviews = db.scalars(
        select(FlashcardReview).where(
            FlashcardReview.user_id == current_user.id,
            FlashcardReview.due_at <= datetime.utcnow(),
        )
    ).all()
    result = []
    for r in reviews:
        w = db.get(VocabularyWord, r.word_id)
        if w:
            result.append(FlashcardOut(review_id=r.id, due_at=r.due_at, word=VocabOut.model_validate(w)))
    return result


@router.post("/review/{review_id}")
def submit_review(review_id: int, payload: FlashcardReviewIn, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    review = db.get(FlashcardReview, review_id)
    if not review or review.user_id != current_user.id:
        raise HTTPException(status_code=404, detail="Review item not found")

    quality = max(0, min(5, payload.quality))
    if quality < 3:
        review.repetition = 0
        review.interval_days = 1
    else:
        review.repetition += 1
        if review.repetition == 1:
            review.interval_days = 1
        elif review.repetition == 2:
            review.interval_days = 3
        else:
            review.interval_days = int(review.interval_days * 1.8)

    review.due_at = datetime.utcnow() + timedelta(days=review.interval_days)
    current_user.xp_points += 5 + quality
    current_user.level = recalculate_level(current_user.xp_points)
    db.commit()
    return {"message": "Review recorded", "next_due": review.due_at.isoformat(), "xp": current_user.xp_points}
