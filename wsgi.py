"""Puente para hosting WSGI-only (como PythonAnywhere plan gratuito).

FastAPI/Starlette son ASGI; este archivo envuelve la app con a2wsgi para
que un servidor WSGI tradicional pueda servirla. Correr local con uvicorn
sigue usando main:app directamente, este archivo solo se usa en el
hosting gratuito."""
from a2wsgi import ASGIMiddleware

from database import get_connection, init_schema
from main import app as _asgi_app

# PythonAnywhere no dispara el evento "startup" de FastAPI en modo WSGI,
# asi que inicializamos el esquema de la base de datos aca directamente.
_conn = get_connection()
init_schema(_conn)
_conn.close()

application = ASGIMiddleware(_asgi_app)
