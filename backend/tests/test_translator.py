from app.services.translator import translate_uz_to_kz


def test_formal_and_spoken_translation():
    formal, spoken = translate_uz_to_kz("Men do'konga boraman")
    assert formal == "Мен дүкенге барамын"
    assert spoken == "Мен дүкенге барам"
