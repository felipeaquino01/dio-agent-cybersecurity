"""
Laboratório educacional de AppSec (versão corrigida).
Mitiga SQL Injection com consultas parametrizadas e protege senhas com hash.
"""

from __future__ import annotations

import hashlib
import hmac
import os
import sqlite3


def hash_password(password: str, salt: bytes | None = None) -> tuple[bytes, bytes]:
    if salt is None:
        salt = os.urandom(16)
    derived = hashlib.scrypt(password.encode("utf-8"), salt=salt, n=2**14, r=8, p=1)
    return salt, derived


def setup_db() -> sqlite3.Connection:
    conn = sqlite3.connect(":memory:")
    cursor = conn.cursor()
    cursor.execute(
        "CREATE TABLE users (id INTEGER PRIMARY KEY, username TEXT UNIQUE, salt BLOB, password_hash BLOB)"
    )
    for username, plain_pw in [("admin", "lab_admin_123"), ("aluno", "lab_aluno_123")]:
        salt, pw_hash = hash_password(plain_pw)
        cursor.execute(
            "INSERT INTO users (username, salt, password_hash) VALUES (?, ?, ?)",
            (username, salt, pw_hash),
        )
    conn.commit()
    return conn


def login(conn: sqlite3.Connection, username: str, password: str):
    cursor = conn.cursor()
    # SEGURO: consulta parametrizada separa código SQL dos dados do usuário
    cursor.execute(
        "SELECT id, username, salt, password_hash FROM users WHERE username = ?",
        (username,),
    )
    row = cursor.fetchone()
    if not row:
        return None

    user_id, found_user, salt, expected_hash = row
    _, candidate_hash = hash_password(password, salt=salt)
    if hmac.compare_digest(candidate_hash, expected_hash):
        return (user_id, found_user)
    return None


if __name__ == "__main__":
    db = setup_db()
    print("Teste legítimo:", login(db, "aluno", "lab_aluno_123"))
    print("Tentativa inválida:", login(db, "' OR '1'='1", "qualquer"))
