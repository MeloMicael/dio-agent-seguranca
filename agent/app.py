import hashlib
import hmac
import logging
import secrets
import sqlite3
from contextlib import closing

DB_PATH = "banco_de_dados.db"
PBKDF2_ITERATIONS = 600_000
MIN_ACCEPTED_ITERATIONS = 100_000
MAX_ACCEPTED_ITERATIONS = 1_000_000


def hash_senha(senha):
    """Gera um hash PBKDF2 para persistir na coluna password_hash."""
    if not isinstance(senha, str) or not senha or len(senha) > 1024:
        raise ValueError("A senha deve ser um texto válido de até 1024 caracteres.")

    sal = secrets.token_bytes(16)
    derivada = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, PBKDF2_ITERATIONS
    )
    return f"pbkdf2_sha256${PBKDF2_ITERATIONS}${sal.hex()}${derivada.hex()}"


def verificar_senha(senha, hash_armazenado):
    """Valida hashes PBKDF2 sem comparar ou armazenar senhas em texto puro."""
    if not isinstance(senha, str) or len(senha) > 1024:
        return False
    if not isinstance(hash_armazenado, str):
        return False

    try:
        algoritmo, iteracoes_texto, sal_hex, hash_hex = hash_armazenado.split("$")
        iteracoes = int(iteracoes_texto)
        sal = bytes.fromhex(sal_hex)
        hash_esperado = bytes.fromhex(hash_hex)
    except (ValueError, TypeError):
        return False

    if (
        algoritmo != "pbkdf2_sha256"
        or not MIN_ACCEPTED_ITERATIONS <= iteracoes <= MAX_ACCEPTED_ITERATIONS
        or len(sal) != 16
        or len(hash_esperado) != 32
    ):
        return False

    hash_calculado = hashlib.pbkdf2_hmac(
        "sha256", senha.encode("utf-8"), sal, iteracoes
    )
    return hmac.compare_digest(hash_calculado, hash_esperado)


def fazer_login(usuario, senha):
    if (
        not isinstance(usuario, str)
        or not usuario
        or len(usuario) > 255
        or not isinstance(senha, str)
        or len(senha) > 1024
    ):
        return "Acesso Negado"

    try:
        with closing(sqlite3.connect(DB_PATH, timeout=5)) as conexao:
            cursor = conexao.execute(
                "SELECT password_hash FROM usuarios WHERE username = ?",
                (usuario,),
            )
            resultado = cursor.fetchone()
    except sqlite3.Error:
        logging.exception("Falha ao consultar as credenciais no banco de dados")
        return "Acesso Negado"

    if resultado and verificar_senha(senha, resultado[0]):
        return "Acesso Permitido"
    return "Acesso Negado"










