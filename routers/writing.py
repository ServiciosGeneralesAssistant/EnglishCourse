"""Seccion de escritura: ejercicios de completar, traducir y responder
preguntas, organizados por nivel CEFR. Sin correccion automatica (seria
sobre-ingenieria para una app de practica personal): el usuario escribe
su respuesta y la compara el mismo contra una respuesta modelo.
"""
from fastapi import APIRouter, HTTPException, Request

from paths import templates
from srs import LEVELS
from writing_data import EXERCISES

router = APIRouter(prefix="/writing")


@router.get("")
def writing_levels(request: Request):
    overview = []
    for lvl in LEVELS:
        count = sum(1 for e in EXERCISES if e["level"] == lvl)
        overview.append({"level": lvl, "count": count})
    return templates.TemplateResponse(
        "writing_levels.html", {"request": request, "overview": overview}
    )


@router.get("/{level}")
def writing_detail(request: Request, level: str):
    if level not in LEVELS:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")
    exercises = [e for e in EXERCISES if e["level"] == level]
    return templates.TemplateResponse(
        "writing_detail.html",
        {"request": request, "level": level, "exercises": exercises},
    )
