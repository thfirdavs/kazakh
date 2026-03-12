from fastapi import APIRouter

from app.schemas.schemas import TranslateIn, TranslateOut
from app.services.translator import translate_uz_to_kz

router = APIRouter(prefix="/api/translator", tags=["translator"])


@router.post("/translate", response_model=TranslateOut)
def translate(payload: TranslateIn):
    formal, spoken = translate_uz_to_kz(payload.text)
    return TranslateOut(formal=formal, spoken=spoken)
