"""Flashcards con repeticion espaciada: el modo de practica principal."""
from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates

from database import get_connection
from srs import record_review

router = APIRouter(prefix="/practice")
templates = Jinja2Templates(directory="templates")


def _fetch_next_phrase(conn, current_level):
    """Trae la proxima tarjeta: primero revisiones vencidas de cualquier
    nivel, y si no hay, frases nuevas del nivel actual del usuario."""
    return conn.execute(
        """SELECT p.* FROM phrases p
           LEFT JOIN progress pr ON pr.phrase_id = p.id
           WHERE (pr.phrase_id IS NULL AND p.level = ?)
              OR (pr.next_review <= date('now'))
           ORDER BY (pr.next_review IS NULL) DESC, pr.next_review ASC
           LIMIT 1""",
        (current_level,),
    ).fetchone()


@router.get("")
def practice_page(request: Request):
    return templates.TemplateResponse("practice.html", {"request": request})


@router.get("/next")
def next_card(request: Request):
    conn = get_connection()
    current_level = conn.execute(
        "SELECT current_level FROM user_stats WHERE id=1"
    ).fetchone()[0]
    phrase = _fetch_next_phrase(conn, current_level)
    conn.close()
    return templates.TemplateResponse(
        "partials/practice_card.html",
        {"request": request, "phrase": phrase},
    )


@router.post("/answer")
def answer_card(request: Request, phrase_id: int = Form(...), grade: str = Form(...)):
    conn = get_connection()
    result = record_review(conn, phrase_id, grade)
    current_level = conn.execute(
        "SELECT current_level FROM user_stats WHERE id=1"
    ).fetchone()[0]
    phrase = _fetch_next_phrase(conn, current_level)
    conn.close()
    return templates.TemplateResponse(
        "partials/practice_card.html",
        {"request": request, "phrase": phrase, "leveled_up": result["leveled_up"]},
    )
