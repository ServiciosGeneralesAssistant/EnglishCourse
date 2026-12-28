"""Sistema de repeticion espaciada tipo Leitner + logica de niveles CEFR.

Una sola funcion (record_review) es el punto de entrada para CUALQUIER
tipo de practica (flashcards, listening, speaking). DRY: todas alimentan
el mismo motor de memoria en vez de tener 3 sistemas de puntaje distintos.
"""
from datetime import date, timedelta
import sqlite3

LEVELS = ["0", "A1", "A2", "B1", "B2", "C1", "C2"]

# dias hasta la proxima revision segun la "caja" de Leitner (0 a 6)
BOX_INTERVAL_DAYS = {0: 0, 1: 1, 2: 2, 3: 4, 4: 7, 5: 15, 6: 30}
MAX_BOX = 6
MASTERY_BOX = 4  # a partir de esta caja, la frase cuenta como "dominada"
MASTERY_RATIO_TO_LEVEL_UP = 0.85  # 85% del nivel dominado -> sube de nivel

XP_BY_GRADE = {"again": 1, "hard": 3, "good": 5, "easy": 8}


def _next_box(current_box: int, grade: str) -> int:
    if grade == "again":
        return 0
    if grade == "hard":
        return max(1, current_box)
    if grade == "good":
        return min(MAX_BOX, current_box + 1)
    if grade == "easy":
        return min(MAX_BOX, current_box + 2)
    raise ValueError(f"grade desconocido: {grade}")


def _next_review_date(box: int) -> str:
    days = BOX_INTERVAL_DAYS.get(box, 30)
    return (date.today() + timedelta(days=days)).isoformat()


def score_to_grade(score: float) -> str:
    """Convierte un puntaje de pronunciacion (0-1) en un grado Leitner."""
    if score >= 0.85:
        return "good"
    if score >= 0.6:
        return "hard"
    return "again"


def _update_streak(conn: sqlite3.Connection) -> None:
    today = date.today().isoformat()
    row = conn.execute("SELECT streak, last_practice_date FROM user_stats WHERE id=1").fetchone()
    last = row["last_practice_date"]
    streak = row["streak"]
    if last == today:
        pass  # ya se practico hoy, no tocar la racha
    elif last == (date.today() - timedelta(days=1)).isoformat():
        streak += 1
    else:
        streak = 1
    conn.execute(
        "UPDATE user_stats SET streak=?, last_practice_date=? WHERE id=1",
        (streak, today),
    )


def _maybe_level_up(conn: sqlite3.Connection) -> str | None:
    current = conn.execute("SELECT current_level FROM user_stats WHERE id=1").fetchone()[0]
    idx = LEVELS.index(current)
    if idx == len(LEVELS) - 1:
        return None  # ya esta en el nivel maximo

    total = conn.execute(
        "SELECT COUNT(*) FROM phrases WHERE level=?", (current,)
    ).fetchone()[0]
    if total == 0:
        return None

    mastered = conn.execute(
        """SELECT COUNT(*) FROM phrases p
           JOIN progress pr ON pr.phrase_id = p.id
           WHERE p.level=? AND pr.box >= ?""",
        (current, MASTERY_BOX),
    ).fetchone()[0]

    if mastered / total >= MASTERY_RATIO_TO_LEVEL_UP:
        new_level = LEVELS[idx + 1]
        conn.execute("UPDATE user_stats SET current_level=? WHERE id=1", (new_level,))
        return new_level
    return None


def record_review(conn: sqlite3.Connection, phrase_id: int, grade: str) -> dict:
    """Registra una respuesta (de flashcard, listening o speaking) y
    actualiza memoria, racha, XP y nivel. Devuelve info para la UI."""
    row = conn.execute("SELECT * FROM progress WHERE phrase_id=?", (phrase_id,)).fetchone()
    current_box = row["box"] if row else 0
    new_box = _next_box(current_box, grade)
    next_review = _next_review_date(new_box)
    today = date.today().isoformat()

    if row:
        correct = row["correct_count"] + (1 if grade != "again" else 0)
        wrong = row["wrong_count"] + (1 if grade == "again" else 0)
        conn.execute(
            """UPDATE progress SET box=?, next_review=?, correct_count=?,
               wrong_count=?, last_seen=? WHERE phrase_id=?""",
            (new_box, next_review, correct, wrong, today, phrase_id),
        )
    else:
        conn.execute(
            """INSERT INTO progress (phrase_id, box, next_review, correct_count,
               wrong_count, last_seen) VALUES (?, ?, ?, ?, ?, ?)""",
            (phrase_id, new_box, next_review, 1 if grade != "again" else 0,
             1 if grade == "again" else 0, today),
        )

    conn.execute("UPDATE user_stats SET xp = xp + ? WHERE id=1", (XP_BY_GRADE[grade],))
    _update_streak(conn)
    leveled_up = _maybe_level_up(conn)
    conn.commit()

    return {"new_box": new_box, "leveled_up": leveled_up}


def level_overview(conn: sqlite3.Connection) -> list[dict]:
    """Resumen de progreso por nivel, para la pantalla de niveles."""
    current = conn.execute("SELECT current_level FROM user_stats WHERE id=1").fetchone()[0]
    overview = []
    for lvl in LEVELS:
        total = conn.execute("SELECT COUNT(*) FROM phrases WHERE level=?", (lvl,)).fetchone()[0]
        mastered = conn.execute(
            """SELECT COUNT(*) FROM phrases p JOIN progress pr ON pr.phrase_id = p.id
               WHERE p.level=? AND pr.box >= ?""",
            (lvl, MASTERY_BOX),
        ).fetchone()[0]
        pct = round(100 * mastered / total) if total else 0
        overview.append({
            "level": lvl,
            "total": total,
            "mastered": mastered,
            "pct": pct,
            "is_current": lvl == current,
            "reached": LEVELS.index(lvl) <= LEVELS.index(current),
        })
    return overview
