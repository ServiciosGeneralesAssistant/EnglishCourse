"""Crea la base de datos y agrega al banco de frases las que falten.
Correr cada vez que agregues frases nuevas a seed_data.py: es idempotente
por frase (compara por el texto en ingles), asi que nunca duplica lo que
ya existe NI borra el progreso de lo que el usuario ya viene practicando.
"""
from database import get_connection, init_schema
from seed_data import PHRASES


def seed_phrases(conn):
    existing_english = {
        row[0] for row in conn.execute("SELECT english FROM phrases")
    }
    new_phrases = [p for p in PHRASES if p["english"] not in existing_english]

    if not new_phrases:
        print(f"Las {len(PHRASES)} frases del banco ya estan en la base de datos.")
        return

    for p in new_phrases:
        conn.execute(
            """INSERT INTO phrases (level, category, type, english, spanish,
               example_en, example_es, notes)
               VALUES (:level, :category, :type, :english, :spanish,
               :example_en, :example_es, :notes)""",
            p,
        )
    conn.commit()
    print(f"Se agregaron {len(new_phrases)} frases nuevas (de {len(PHRASES)} en el banco total).")


if __name__ == "__main__":
    conn = get_connection()
    init_schema(conn)
    seed_phrases(conn)
    conn.close()
    print("Base de datos lista: data.db")
