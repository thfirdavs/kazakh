LEXICON = {
    "men": "Мен",
    "do'konga": "дүкенге",
    "boraman": "барамын",
    "salom": "Сәлем",
    "qalaysan": "қалайсың",
}


def translate_uz_to_kz(text: str) -> tuple[str, str]:
    words = text.lower().split()
    translated = [LEXICON.get(w, w) for w in words]
    formal = " ".join(translated)
    spoken = formal.replace("мын", "м").replace("мін", "м")
    return formal, spoken
