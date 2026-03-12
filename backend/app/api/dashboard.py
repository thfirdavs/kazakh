from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.db.session import get_db
from app.models.models import CompletedLesson, SavedWord, User
from app.schemas.schemas import DashboardOut

router = APIRouter(prefix="/api/dashboard", tags=["dashboard"])


@router.get("/overview", response_model=DashboardOut)
def overview(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    saved_words = db.scalar(select(func.count()).select_from(SavedWord).where(SavedWord.user_id == current_user.id)) or 0
    completed_lessons = (
        db.scalar(select(func.count()).select_from(CompletedLesson).where(CompletedLesson.user_id == current_user.id)) or 0
    )
    return DashboardOut(
        xp_points=current_user.xp_points,
        level=current_user.level,
        streak=current_user.streak,
        saved_words=saved_words,
        completed_lessons=completed_lessons,
    )
