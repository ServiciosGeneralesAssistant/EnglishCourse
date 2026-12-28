"""Flashcards de vocabulario: la misma palabra en ingles por un lado,
su traduccion al espanol por el otro, con audio. Reutiliza el banco de
vocab_data.py (no duplica datos) y las agrupa por nivel CEFR.
"""
from fastapi import APIRouter, HTTPException, Request

from paths import templates
from srs import LEVELS
from vocab_data import VOCAB

router = APIRouter(prefix="/flashcards")


@router.get("")
def flashcards_levels(request: Request):
    overview = []
    for lvl in LEVELS:
        count = sum(1 for w in VOCAB if w["level"] == lvl)
        overview.append({"level": lvl, "count": count})
    return templates.TemplateResponse(
        "flashcards_levels.html", {"request": request, "overview": overview}
    )


@router.get("/{level}")
def flashcards_detail(request: Request, level: str):
    if level not in LEVELS:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    deck = [w for w in VOCAB if w["level"] == level]
    return templates.TemplateResponse(
        "flashcards_detail.html", {"request": request, "level": level, "deck": deck}
    )
