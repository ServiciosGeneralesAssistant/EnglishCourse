"""Mapa de niveles: cuanto llevas dominado de cada nivel CEFR, y el
detalle de todo lo que hay que aprender en cada uno."""
from fastapi import APIRouter, HTTPException, Request

from database import get_connection
from paths import templates
from srs import LEVELS, MASTERY_BOX, level_overview

router = APIRouter(prefix="/levels")


@router.get("")
def levels_page(request: Request):
    conn = get_connection()
    overview = level_overview(conn)
    conn.close()
    return templates.TemplateResponse(
        "levels.html", {"request": request, "overview": overview}
    )


def _mastery_status(box: int) -> str:
    if box < 0:
        return "nueva"
    if box >= MASTERY_BOX:
        return "dominada"
    return "en_progreso"


@router.get("/{level}")
def level_detail(request: Request, level: str):
    if level not in LEVELS:
        raise HTTPException(status_code=404, detail="Nivel no encontrado")

    conn = get_connection()
    rows = conn.execute(
        """SELECT p.*, COALESCE(pr.box, -1) AS box FROM phrases p
           LEFT JOIN progress pr ON pr.phrase_id = p.id
           WHERE p.level = ?
           ORDER BY p.category, p.id""",
        (level,),
    ).fetchall()
    conn.close()

    categories: dict[str, list[dict]] = {}
    for row in rows:
        item = dict(row)
        item["status"] = _mastery_status(item["box"])
        categories.setdefault(item["category"], []).append(item)

    return templates.TemplateResponse(
        "level_detail.html",
        {"request": request, "level": level, "categories": categories},
    )
