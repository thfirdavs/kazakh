from fastapi import APIRouter, Depends
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.models.models import Dialogue

router = APIRouter(prefix="/api/dialogues", tags=["dialogues"])


@router.get("")
def list_dialogues(db: Session = Depends(get_db)):
    return list(db.scalars(select(Dialogue)))
