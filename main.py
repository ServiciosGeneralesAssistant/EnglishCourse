"""Punto de entrada de la app. Solo arma el servidor y conecta routers:
toda la logica vive en los modulos correspondientes (SRP)."""
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

from database import get_connection, init_schema
from paths import STATIC_DIR
from routers import dashboard, practice, listening, speaking, levels, conversations, phonics, reading, writing, grammar, vocab, flashcards, verbs

app = FastAPI(title="Ingles Fluido")

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")

app.include_router(dashboard.router)
app.include_router(practice.router)
app.include_router(listening.router)
app.include_router(speaking.router)
app.include_router(levels.router)
app.include_router(conversations.router)
app.include_router(phonics.router)
app.include_router(reading.router)
app.include_router(writing.router)
app.include_router(grammar.router)
app.include_router(vocab.router)
app.include_router(flashcards.router)
app.include_router(verbs.router)


@app.on_event("startup")
def startup():
    conn = get_connection()
    init_schema(conn)
    conn.close()
