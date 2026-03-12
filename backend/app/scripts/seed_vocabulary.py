from sqlalchemy import select, func

from app.db.session import SessionLocal
from app.models.models import VocabularyWord

CATEGORIES = [
    "daily_life",
    "verbs",
    "adjectives",
    "food",
    "travel",
    "business",
    "numbers",
    "emotions",
    "slang",
]

BASE_WORDS = {
    "daily_life": ("Сөз", "Söz", "So'z"),
    "verbs": ("Істе", "Iste", "Qilmoq"),
    "adjectives": ("Сапа", "Sapa", "Sifat"),
    "food": ("Тағам", "Tağam", "Taom"),
    "travel": ("Сапар", "Sapar", "Sayohat"),
    "business": ("Кәсіп", "Käsip", "Biznes"),
    "numbers": ("Сан", "San", "Son"),
    "emotions": ("Көңіл", "Köñil", "Hissiyot"),
    "slang": ("Жаргон", "Jarğon", "Sleng"),
}


def difficulty(i: int) -> str:
    if i % 10 < 4:
        return "beginner"
    if i % 10 < 8:
        return "intermediate"
    return "advanced"


def run(target: int = 5200):
    db = SessionLocal()
    existing = db.scalar(select(func.count()).select_from(VocabularyWord)) or 0
    if existing >= target:
        print(f"Vocabulary already seeded: {existing}")
        return

    per_category = target // len(CATEGORIES)
    data = []
    for c in CATEGORIES:
        kz, latin, uz = BASE_WORDS[c]
        for i in range(per_category):
            suffix = i + 1
            item = VocabularyWord(
                kazakh_word=f"{kz} {suffix}",
                transcription=f"{latin} {suffix}",
                uzbek_translation=f"{uz} {suffix}",
                pronunciation_audio=f"/audio/{c}/{suffix}.mp3",
                example_sentence=f"{kz} {suffix} бүгін қолданамыз.",
                example_translation=f"Bugun {uz.lower()} {suffix} ni ishlatamiz.",
                category=c,
                difficulty_level=difficulty(i),
            )
            data.append(item)

    db.bulk_save_objects(data)
    db.commit()
    count = db.scalar(select(func.count()).select_from(VocabularyWord))
    print(f"Seeded total vocabulary words: {count}")


if __name__ == "__main__":
    run()
