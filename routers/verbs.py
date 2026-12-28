"""Seccion de verbos: presente, pasado y participio, cada uno con su
propio boton de audio. Reutiliza los verbos ya cargados en vocab_data.py
(no duplica datos) y los agrupa por nivel CEFR.
"""
from fastapi import APIRouter, HTTPException, Request

from paths import templates
from srs import LEVELS
from vocab_data import VOCAB

router = APIRouter(prefix="/verbs")

VERB_CATEGORIES = ("verbo irregular", "verbo regular")


def _split_form(raw):
    """'was/were' -> texto a mostrar completo, texto a pronunciar solo
    la primera alternativa (TTS no lee bien 'was/were' de corrido)."""
    display = raw.strip()
    speak_text = display.split("/")[0].strip()
    return {"display": display, "speak": speak_text}


def _parse_verb(entry):
    past_raw, participle_raw = [p.strip() for p in entry["forms"].split(" - ")]
    return {
        "word": entry["word"],
        "level": entry["level"],
        "category": entry["category"],
        "meaning_es": entry["meaning_es"],
        "example_en": entry["example_en"],
        "example_es": entry["example_es"],
        "present": {"display": entry["word"], "speak": entry["word"]},
        "past": _split_form(past_raw),
        "participle": _split_form(participle_raw),
    }


VERBS = [_parse_verb(v) for v in VOCAB if v["category"] in VERB_CATEGORIES]


@router.get("")
def verbs_levels(request: Request):
    overview = []
    for lvl in LEVELS:
        count = sum(1 for v in VERBS if v["level"] == lvl)
        overview.append({"level": lvl, "count": count})
    return templates.TemplateResponse(
        "verbs_levels.html", {"request": request, "overview": overview}
    )


@router.get("/{level}")
def verbs_detail(request: Request, level: str):
    if level not in LEVELS:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    verbs = [v for v in VERBS if v["level"] == level]
    return templates.TemplateResponse(
        "verbs_detail.html", {"request": request, "level": level, "verbs": verbs}
    )
