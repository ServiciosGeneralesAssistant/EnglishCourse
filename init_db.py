"""Crea la base de datos y la llena con el banco de frases si esta vacia.
Correr una sola vez (o cada vez que agregues frases nuevas a seed_data.py,
es idempotente: no duplica lo que ya existe)."""
from database import get_connection, init_schema
from seed_data import PHRASES


def seed_phrases(conn):
    existing = conn.execute("SELECT COUNT(*) FROM phrases").fetchone()[0]
    if existing > 0:
        print(f"Ya hay {existing} frases en la base de datos, no se vuelve a sembrar.")
        return

    for p in PHRASES:
        conn.execute(
            """INSERT INTO phrases (level, category, type, english, spanish,
               example_en, example_es, notes)
               VALUES (:level, :category, :type, :english, :spanish,
               :example_en, :example_es, :notes)""",
            p,
        )
    conn.commit()
    print(f"Se sembraron {len(PHRASES)} frases.")


if __name__ == "__main__":
    conn = get_connection()
    init_schema(conn)
    seed_phrases(conn)
    conn.close()
    print("Base de datos lista: data.db")
