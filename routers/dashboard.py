"""Pantalla principal: estadisticas, racha, XP y acceso rapido."""
from fastapi import APIRouter, Request
from fastapi.templating import Jinja2Templates

from database import get_connection
from srs import level_overview

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/")
def dashboard(request: Request):
    conn = get_connection()
    stats = conn.execute("SELECT * FROM user_stats WHERE id=1").fetchone()
    overview = level_overview(conn)

    today_phrases = conn.execute(
        """SELECT COUNT(*) FROM phrases p
           LEFT JOIN progress pr ON pr.phrase_id = p.id
           WHERE (pr.phrase_id IS NULL AND p.level = ?)
              OR (pr.next_review <= date('now'))""",
        (stats["current_level"],),
    ).fetchone()[0]
    conn.close()

    return templates.TemplateResponse(
        "dashboard.html",
        {
            "request": request,
            "stats": stats,
            "overview": overview,
            "due_today": today_phrases,
        },
    )
