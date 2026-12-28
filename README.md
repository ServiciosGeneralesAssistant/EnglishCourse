# Ingles Fluido

App para practicar ingles hablado todos los dias: desde la fonetica basica
hasta conversacion avanzada, por niveles CEFR (0, A1 a C2), pronunciacion,
comprension auditiva y dialogos guiados. Se abre en el navegador, guarda
tu progreso en un archivo SQLite.

## Que incluye

- **Fonetica** (antes de empezar): el alfabeto completo y los sonidos mas
  dificiles para hispanohablantes (TH, R, V vs B, etc.), con audio y
  explicacion en espanol.
- **Practicar**: tarjetas de frases con repeticion espaciada (como Anki),
  organizadas en 7 niveles (0, A1, A2, B1, B2, C1, C2). El nivel 0 cubre
  los fundamentos absolutos (numeros, colores, dias, familia, verbos
  basicos) para alguien que arranca de cero. El banco tiene 333 frases
  en total. Cada frase tiene el significado en espanol, un ejemplo de uso
  y, si aplica, una nota de uso (modismos, registro formal/informal, etc).
- **Escuchar**: quiz de comprension auditiva (se reproduce la frase en
  ingles y eliges el significado correcto en espanol entre 4 opciones).
- **Hablar**: el navegador te escucha por el microfono y te compara contra
  la frase modelo, dandote un puntaje de pronunciacion.
- **Conversar**: dialogos cortos para leer en voz alta (tecnica de
  "shadowing": escuchar e imitar ritmo y entonacion).
- **Niveles**: mapa de progreso A1 a C2. Subis de nivel automaticamente
  cuando dominas el 85% de las frases del nivel actual.

## Como correrla

Requisitos: Python 3.11+ y `uv`.

```
cd C:\Repos\InglesFluido
uv venv
uv pip install -r requirements.txt --index-url https://pypi.ci.artifacts.walmart.com/artifactory/api/pypi/external-pypi/simple --native-tls
.venv\Scripts\python.exe init_db.py
.venv\Scripts\uvicorn.exe main:app --reload
```

Despues abri `http://127.0.0.1:8000` en **Chrome o Edge** (el reconocimiento
de voz para la practica de hablar solo funciona bien en esos navegadores).

## Como agregar mas frases

Todo el contenido vive en `seed_data.py` (frases) y `conversations_data.py`
(dialogos). Para sumar mas, agrega diccionarios con el mismo formato y
volve a correr `init_db.py` (es idempotente: no duplica lo que ya existe,
asi que para recargar contenido nuevo hay que borrar `data.db` y
correrlo de nuevo, o insertar manualmente).

## Resetear tu progreso

Borra el archivo `data.db` y volve a correr `init_db.py`. Perdes racha,
XP y nivel, pero el banco de frases se vuelve a sembrar igual.

## Limitaciones honestas

- El reconocimiento de voz usa el motor del navegador (Web Speech API):
  es bueno pero no perfecto, y en Chrome necesita conexion a internet.
- Esta app te da vocabulario, oido y repeticion. **No reemplaza hablar
  con una persona real.** Para fluidez de verdad, combinala con 2-3
  conversaciones reales por semana (tutor de iTalki/Preply o intercambio
  de idiomas). Ver `PLAN_3_MESES.md` para el combo completo.

## Usarla desde cualquier dispositivo (gratis)

Ver `DEPLOY.md` para publicarla gratis en internet (GitHub + PythonAnywhere)
y poder abrirla desde el celular u otra PC sin estar en la misma red.

## Stack

FastAPI + Jinja2 + HTMX + Tailwind (CDN) + SQLite. Sin frameworks de
frontend pesados, sin build step: abrir y listo.
