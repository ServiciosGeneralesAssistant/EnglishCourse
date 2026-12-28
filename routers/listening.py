"""Quiz de listening: se reproduce el audio (TTS en el navegador) y el
usuario elige el significado correcto en español entre varias opciones."""
import random

from fastapi import APIRouter, Request, Form
from fastapi.templating import Jinja2Templates

from database import get_connection
from srs import record_review

router = APIRouter(prefix="/listening")
templates = Jinja2Templates(directory="templates")


def _build_question(conn, current_level):
    target = conn.execute(
        "SELECT * FROM phrases WHERE level <= ? ORDER BY RANDOM() LIMIT 1",
        (current_level,),
    ).fetchone()
    if target is None:
        return None, []

    distractors = conn.execute(
        """SELECT * FROM phrases WHERE level = ? AND id != ?
           ORDER BY RANDOM() LIMIT 3""",
        (target["level"], target["id"]),
    ).fetchall()

    options = list(distractors) + [target]
    random.shuffle(options)
    return target, options


@router.get("")
def listening_page(request: Request):
    return templates.TemplateResponse("listening.html", {"request": request})


@router.get("/next")
def next_question(request: Request):
    conn = get_connection()
    current_level = conn.execute(
        "SELECT current_level FROM user_stats WHERE id=1"
    ).fetchone()[0]
    target, options = _build_question(conn, current_level)
    conn.close()
    return templates.TemplateResponse(
        "partials/listening_question.html",
        {"request": request, "target": target, "options": options},
    )


@router.post("/check")
def check_answer(request: Request, target_id: int = Form(...), selected_id: int = Form(...)):
    conn = get_connection()
    correct = target_id == selected_id
    record_review(conn, target_id, "good" if correct else "again")
    target = conn.execute("SELECT * FROM phrases WHERE id=?", (target_id,)).fetchone()
    conn.close()
    return templates.TemplateResponse(
        "partials/listening_result.html",
        {"request": request, "correct": correct, "target": target},
    )
