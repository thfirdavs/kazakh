from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base


class User(Base):
    __tablename__ = "users"
    id: Mapped[int] = mapped_column(Integer, primary_key=True, index=True)
    username: Mapped[str] = mapped_column(String(50), unique=True, nullable=False)
    email: Mapped[str] = mapped_column(String(120), unique=True, nullable=False)
    password_hash: Mapped[str] = mapped_column(String(255), nullable=False)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    xp_points: Mapped[int] = mapped_column(Integer, default=0)
    level: Mapped[int] = mapped_column(Integer, default=1)
    streak: Mapped[int] = mapped_column(Integer, default=0)
    avatar: Mapped[str | None] = mapped_column(String(255), nullable=True)


class VocabularyWord(Base):
    __tablename__ = "vocabulary_words"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    kazakh_word: Mapped[str] = mapped_column(String(120), index=True)
    transcription: Mapped[str] = mapped_column(String(120))
    uzbek_translation: Mapped[str] = mapped_column(String(120), index=True)
    pronunciation_audio: Mapped[str] = mapped_column(String(255), default="")
    example_sentence: Mapped[str] = mapped_column(Text)
    example_translation: Mapped[str] = mapped_column(Text)
    category: Mapped[str] = mapped_column(String(50), index=True)
    difficulty_level: Mapped[str] = mapped_column(String(20), index=True)


class UserWord(Base):
    __tablename__ = "user_words"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    kazakh_word: Mapped[str] = mapped_column(String(120))
    transcription: Mapped[str] = mapped_column(String(120))
    uzbek_translation: Mapped[str] = mapped_column(String(120))
    example_sentence: Mapped[str] = mapped_column(Text)
    example_translation: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    moderated: Mapped[bool] = mapped_column(Boolean, default=False)


class SavedWord(Base):
    __tablename__ = "saved_words"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    word_id: Mapped[int] = mapped_column(ForeignKey("vocabulary_words.id"))


class GrammarLesson(Base):
    __tablename__ = "grammar_lessons"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(120))
    section: Mapped[str] = mapped_column(String(80), index=True)
    explanation: Mapped[str] = mapped_column(Text)
    examples: Mapped[str] = mapped_column(Text)
    exercises: Mapped[str] = mapped_column(Text)


class Dialogue(Base):
    __tablename__ = "dialogues"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    topic: Mapped[str] = mapped_column(String(80))
    kazakh_text: Mapped[str] = mapped_column(Text)
    uzbek_translation: Mapped[str] = mapped_column(Text)
    audio_url: Mapped[str] = mapped_column(String(255), default="")


class FlashcardReview(Base):
    __tablename__ = "flashcard_reviews"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    word_id: Mapped[int] = mapped_column(ForeignKey("vocabulary_words.id"))
    repetition: Mapped[int] = mapped_column(Integer, default=0)
    interval_days: Mapped[int] = mapped_column(Integer, default=1)
    ease_factor: Mapped[int] = mapped_column(Integer, default=250)
    due_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)


class CompletedLesson(Base):
    __tablename__ = "completed_lessons"
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"))
    lesson_id: Mapped[int] = mapped_column(ForeignKey("grammar_lessons.id"))
    completed_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
