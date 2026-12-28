"""Dialogos guiados para practicar conversacion (lectura + shadowing)."""
from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from conversations_data import CONVERSATIONS

router = APIRouter(prefix="/conversations")
templates = Jinja2Templates(directory="templates")


@router.get("")
def conversations_page(request: Request):
    return templates.TemplateResponse(
        "conversations.html", {"request": request, "conversations": CONVERSATIONS}
    )
