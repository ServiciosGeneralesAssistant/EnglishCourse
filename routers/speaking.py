"""Practica de pronunciacion: el navegador escucha al usuario (Web Speech
API) y el servidor compara el texto reconocido contra la frase objetivo."""
from datetime import datetime

from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates

from database import get_connection
from srs import record_review, score_to_grade

router = APIRouter(prefix="/speaking")
templates = Jinja2Templates(directory="templates")


@router.get("")
def speaking_page(request: Request):
    return templates.TemplateResponse("speaking.html", {"request": request})


@router.get("/next")
def next_phrase(request: Request):
    conn = get_connection()
    current_level = conn.execute(
        "SELECT current_level FROM user_stats WHERE id=1"
    ).fetchone()[0]
    phrase = conn.execute(
        "SELECT * FROM phrases WHERE level <= ? ORDER BY RANDOM() LIMIT 1",
        (current_level,),
    ).fetchone()
    conn.close()
    return templates.TemplateResponse(
        "partials/speaking_card.html", {"request": request, "phrase": phrase}
    )


@router.post("/log")
def log_attempt(
    request: Request,
    phrase_id: int = Form(...),
    heard_text: str = Form(""),
    score: float = Form(...),
):
    conn = get_connection()
    conn.execute(
        """INSERT INTO speaking_attempts (phrase_id, heard_text, score, created_at)
           VALUES (?, ?, ?, ?)""",
        (phrase_id, heard_text, score, datetime.now().isoformat()),
    )
    conn.commit()
    grade = score_to_grade(score)
    record_review(conn, phrase_id, grade)
    phrase = conn.execute("SELECT * FROM phrases WHERE id=?", (phrase_id,)).fetchone()
    conn.close()
    return templates.TemplateResponse(
        "partials/speaking_result.html",
        {"request": request, "phrase": phrase, "score": score, "heard_text": heard_text, "grade": grade},
    )
