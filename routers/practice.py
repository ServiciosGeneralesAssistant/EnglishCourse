"""Flashcards con repeticion espaciada: el modo de practica principal.

Soporta dos modos:
- practica general (sin `level`): revisiones vencidas de cualquier nivel +
  frases nuevas del nivel actual del usuario (comportamiento historico).
- practica enfocada en un nivel (`?level=X`, desde la pestaña de ese
  nivel): solo frases de ESE nivel, nuevas o vencidas, hasta dominarlo.
"""
from fastapi import APIRouter, Form, Request

from database import get_connection
from paths import templates
from srs import record_review

router = APIRouter(prefix="/practice")


def _fetch_next_phrase(conn, level: str | None, current_level: str):
    if level:
        return conn.execute(
            """SELECT p.* FROM phrases p
               LEFT JOIN progress pr ON pr.phrase_id = p.id
               WHERE p.level = ?
                 AND (pr.phrase_id IS NULL OR pr.next_review <= date('now'))
               ORDER BY (pr.next_review IS NULL) DESC, pr.next_review ASC
               LIMIT 1""",
            (level,),
        ).fetchone()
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
def practice_page(request: Request, level: str | None = None):
    return templates.TemplateResponse(
        "practice.html", {"request": request, "level": level}
    )


@router.get("/next")
def next_card(request: Request, level: str | None = None):
    conn = get_connection()
    current_level = conn.execute(
        "SELECT current_level FROM user_stats WHERE id=1"
    ).fetchone()[0]
    phrase = _fetch_next_phrase(conn, level, current_level)
    conn.close()
    return templates.TemplateResponse(
        "partials/practice_card.html",
        {"request": request, "phrase": phrase, "level": level},
    )


@router.post("/answer")
def answer_card(
    request: Request,
    phrase_id: int = Form(...),
    grade: str = Form(...),
    level: str | None = Form(None),
):
    conn = get_connection()
    result = record_review(conn, phrase_id, grade)
    current_level = conn.execute(
        "SELECT current_level FROM user_stats WHERE id=1"
    ).fetchone()[0]
    phrase = _fetch_next_phrase(conn, level, current_level)
    conn.close()
    return templates.TemplateResponse(
        "partials/practice_card.html",
        {
            "request": request,
            "phrase": phrase,
            "leveled_up": result["leveled_up"],
            "level": level,
        },
    )
