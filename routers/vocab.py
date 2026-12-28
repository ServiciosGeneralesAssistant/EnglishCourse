"""Seccion de vocabulario activo: verbos, adjetivos y conectores de uso
frecuente, con significado, ejemplo y audio. Contenido de referencia,
sin SRS: se puede repasar libremente como un diccionario de bolsillo.
"""
from fastapi import APIRouter, Request

from paths import templates
from vocab_data import VOCAB

router = APIRouter(prefix="/vocab")


@router.get("")
def vocab_list(request: Request):
    categories = []
    seen = []
    for item in VOCAB:
        if item["category"] not in seen:
            seen.append(item["category"])
    for cat in seen:
        categories.append({
            "name": cat,
            "words": [w for w in VOCAB if w["category"] == cat],
        })
    return templates.TemplateResponse(
        "vocab_list.html", {"request": request, "categories": categories}
    )
