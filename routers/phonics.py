"""Seccion de fonetica: referencia + practica de pronunciacion de letras
y sonidos. No usa el motor SRS, es una guia de consulta/practica libre."""
from fastapi import APIRouter, Request

from paths import templates
from phonics_data import ALPHABET, SOUNDS

router = APIRouter(prefix="/phonics")


@router.get("")
def phonics_page(request: Request):
    return templates.TemplateResponse(
        "phonics.html",
        {"request": request, "alphabet": ALPHABET, "sounds": SOUNDS},
    )
