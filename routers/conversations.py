"""Dialogos guiados para practicar conversacion (lectura + shadowing)."""
from fastapi import APIRouter, Request

from conversations_data import CONVERSATIONS
from paths import templates

router = APIRouter(prefix="/conversations")


@router.get("")
def conversations_page(request: Request):
    return templates.TemplateResponse(
        "conversations.html", {"request": request, "conversations": CONVERSATIONS}
    )
