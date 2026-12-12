"""
Laboratório educacional de AppSec (código intencionalmente vulnerável).
Use apenas em ambiente local de estudos para testar a análise do agente.
"""

import sqlite3


def setup_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT, password TEXT)"
    )
    cursor.execute(
        "INSERT INTO users (username, password) VALUES ('admin', 'lab_admin_123')"
    )
    cursor.execute(
        "INSERT INTO users (username, password) VALUES ('aluno', 'lab_aluno_123')"
    )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()
    # VULNERÁVEL: concatenação direta de entrada do usuário na query SQL (SQL Injection)
    query = (
        f"SELECT id, username FROM users "
        f"WHERE username = '{username}' AND password = '{password}'"
    )
    cursor.execute(query)
    return cursor.fetchone()


if __name__ == "__main__":
    db = setup_db()
    print("Teste legítimo:", login(db, "aluno", "lab_aluno_123"))
