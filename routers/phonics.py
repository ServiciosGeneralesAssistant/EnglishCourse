"""Seccion de fonetica: referencia + practica de pronunciacion de letras,
vocales y silabas. No usa el motor SRS, es una guia de consulta/practica
libre."""
from fastapi import APIRouter, Request

from paths import templates
from phonics_data import ALPHABET, DIPHTHONGS, SOUNDS, SYLLABLES, VOWELS

router = APIRouter(prefix="/phonics")


@router.get("")
def phonics_page(request: Request):
    return templates.TemplateResponse(
        "phonics.html",
        {
            "request": request,
            "vowels": VOWELS,
            "alphabet": ALPHABET,
            "syllables": SYLLABLES,
            "diphthongs": DIPHTHONGS,
            "sounds": SOUNDS,
        },
    )
