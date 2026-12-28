"""Seccion de lectura: parrafos de cultura general, historia biblica y
politica/actualidad para practicar comprension lectora. No usa el motor
SRS (son lecturas de referencia, no "frases que dominar"). Cada palabra
del texto es clickeable para escuchar su pronunciacion individual, ademas
de poder escuchar el parrafo completo de corrido.
"""
import re

from fastapi import APIRouter, HTTPException, Request

from paths import templates
from reading_data import PASSAGES

router = APIRouter(prefix="/reading")

# quita puntuacion al principio/final de una palabra (pero conserva
# apostrofes internos, para que "father's" se pronuncie entero)
_PUNCTUATION_RE = re.compile(r"^[^A-Za-z']+|[^A-Za-z']+$")


def _tokenize(paragraph: str) -> list[dict]:
    """Separa el parrafo en palabras clickeables: cada token guarda el
    texto tal cual se muestra (con puntuacion) y el texto limpio que se
    debe pronunciar al tocarlo."""
    tokens = []
    for raw in paragraph.split():
        clean = _PUNCTUATION_RE.sub("", raw)
        tokens.append({"display": raw, "speak": clean or raw})
    return tokens


def _find_passage(passage_id: int) -> dict:
    for passage in PASSAGES:
        if passage["id"] == passage_id:
            return passage
    raise HTTPException(status_code=404, detail="Lectura no encontrada")


@router.get("")
def reading_list(request: Request):
    return templates.TemplateResponse(
        "reading_list.html", {"request": request, "passages": PASSAGES}
    )


@router.get("/{passage_id}")
def reading_detail(request: Request, passage_id: int):
    passage = _find_passage(passage_id)
    tokens = _tokenize(passage["paragraph_en"])
    return templates.TemplateResponse(
        "reading_detail.html",
        {"request": request, "passage": passage, "tokens": tokens},
    )
