from datetime import datetime

from pydantic import BaseModel, EmailStr


class RegisterIn(BaseModel):
    username: str
    email: EmailStr
    password: str


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class UserOut(BaseModel):
    id: int
    username: str
    email: str
    xp_points: int
    level: int
    streak: int
    avatar: str | None = None

    class Config:
        from_attributes = True


class UserUpdateIn(BaseModel):
    username: str | None = None
    avatar: str | None = None


class ResetRequestIn(BaseModel):
    email: EmailStr


class ResetConfirmIn(BaseModel):
    email: EmailStr
    new_password: str


class VocabOut(BaseModel):
    id: int
    kazakh_word: str
    transcription: str
    uzbek_translation: str
    pronunciation_audio: str
    example_sentence: str
    example_translation: str
    category: str
    difficulty_level: str

    class Config:
        from_attributes = True


class UserWordIn(BaseModel):
    kazakh_word: str
    transcription: str
    uzbek_translation: str
    example_sentence: str
    example_translation: str


class DashboardOut(BaseModel):
    xp_points: int
    level: int
    streak: int
    saved_words: int
    completed_lessons: int


class TranslateIn(BaseModel):
    text: str


class TranslateOut(BaseModel):
    formal: str
    spoken: str


class FlashcardReviewIn(BaseModel):
    quality: int


class FlashcardOut(BaseModel):
    review_id: int
    due_at: datetime
    word: VocabOut
