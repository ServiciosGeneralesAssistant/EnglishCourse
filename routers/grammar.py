"""Seccion de gramatica activa: modales/auxiliares y tiempos verbales con
su patron completo de preguntas y respuestas. Contenido de referencia,
sin SRS: se puede repasar libremente.
"""
from fastapi import APIRouter, Request

from paths import templates
from grammar_data import MODALS, TENSES

router = APIRouter(prefix="/grammar")


@router.get("")
def grammar_home(request: Request):
    return templates.TemplateResponse("grammar_home.html", {"request": request})


@router.get("/modals")
def grammar_modals(request: Request):
    return templates.TemplateResponse(
        "grammar_modals.html", {"request": request, "modals": MODALS}
    )


@router.get("/tenses")
def grammar_tenses(request: Request):
    return templates.TemplateResponse(
        "grammar_tenses.html", {"request": request, "tenses": TENSES}
    )
