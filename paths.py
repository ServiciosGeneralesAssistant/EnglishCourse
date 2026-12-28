"""Instancia unica de Jinja2Templates con rutas absolutas basadas en la
ubicacion de este archivo (no en el directorio de trabajo). Esto es clave
para que la app funcione igual corriendo local con uvicorn que desplegada
en un hosting donde el CWD puede ser distinto (DRY: un solo lugar define
donde viven las plantillas, en vez de repetirlo en cada router)."""
from pathlib import Path
from fastapi.templating import Jinja2Templates

BASE_DIR = Path(__file__).resolve().parent
TEMPLATES_DIR = BASE_DIR / "templates"
STATIC_DIR = BASE_DIR / "static"

templates = Jinja2Templates(directory=str(TEMPLATES_DIR))
