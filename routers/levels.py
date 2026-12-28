"""Mapa de niveles: cuanto llevas dominado de cada nivel CEFR."""
from fastapi import APIRouter, Request

from database import get_connection
from paths import templates
from srs import level_overview

router = APIRouter(prefix="/levels")


@router.get("")
def levels_page(request: Request):
    conn = get_connection()
    overview = level_overview(conn)
    conn.close()
    return templates.TemplateResponse(
        "levels.html", {"request": request, "overview": overview}
    )
