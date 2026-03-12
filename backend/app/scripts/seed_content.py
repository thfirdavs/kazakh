from sqlalchemy import select, func

from app.db.session import SessionLocal
from app.models.models import Dialogue, GrammarLesson


LESSONS = [
    ("Kazakh Alphabet", "alphabet", "Kazakh has Cyrillic letters and specific sounds.", "Ә, Ө, Ү, Ғ, Қ, Ң", "Pick the correct letter for each sound."),
    ("Pronunciation Basics", "pronunciation", "Stress is often near the end.", "Сәлеметсіз бе", "Match audio to word."),
    ("Nouns and Cases", "nouns", "Kazakh uses case endings.", "дүкенге, үйден", "Fill in correct case ending."),
    ("Verbs in Present", "verbs", "Present tense endings vary by person.", "барамын, барасың", "Choose right ending."),
    ("Tenses", "tenses", "Past, present, future are used daily.", "бардым, барамын, барамын", "Translate tense examples."),
    ("Sentence Order", "sentence_structure", "Typically SOV in Kazakh.", "Мен кітап оқимын", "Reorder words."),
    ("Questions", "questions", "Question particles and intonation.", "Сен барасың ба?", "Convert statement to question."),
]

DIALOGUES = [
    ("In a store", "– Сәлем! Нан бар ма?\n– Иә, бар.", "– Salom! Non bormi?\n– Ha, bor."),
    ("At a restaurant", "– Ас мәзірін беріңізші.\n– Міне, алыңыз.", "– Menyuni bering.\n– Mana, oling."),
    ("Meeting people", "– Атың кім?\n– Менің атым Азамат.", "– Isming nima?\n– Mening ismim Azamat."),
    ("At work", "– Жиналыс сағат нешеде?\n– Сағат үште.", "– Yig'ilish soat nechada?\n– Soat uchda."),
    ("Traveling", "– Бекетке қалай барамын?\n– Тура жүріңіз.", "– Bekatga qanday boraman?\n– To'g'ri yuring."),
]


def run():
    db = SessionLocal()
    if (db.scalar(select(func.count()).select_from(GrammarLesson)) or 0) == 0:
        db.bulk_save_objects([
            GrammarLesson(title=t, section=s, explanation=e, examples=ex, exercises=exr) for t, s, e, ex, exr in LESSONS
        ])
    if (db.scalar(select(func.count()).select_from(Dialogue)) or 0) == 0:
        db.bulk_save_objects([
            Dialogue(topic=t, kazakh_text=k, uzbek_translation=u, audio_url=f"/audio/dialogues/{i+1}.mp3")
            for i, (t, k, u) in enumerate(DIALOGUES)
        ])
    db.commit()
    print("Seeded grammar and dialogues")


if __name__ == "__main__":
    run()
