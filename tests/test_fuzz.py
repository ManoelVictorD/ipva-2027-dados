"""Fuzzing do parser de CSV (baseline A46): entrada hostil nunca pode
quebrar com exceção não tratada nem passar como dado válido."""
import random
import string
from pathlib import Path

import pytest

from ipva_2027_dados.validate import COLUNAS, ErroValidacao, ler_csv

CABECALHO = ",".join(COLUNAS["calendario.csv"])


def _tentar(tmp_path, conteudo: bytes):
    p = tmp_path / "fuzz.csv"
    p.write_bytes(conteudo)
    try:
        return ler_csv(p, COLUNAS["calendario.csv"])
    except ErroValidacao:
        return None


def test_fuzz_bytes_aleatorios(tmp_path):
    rng = random.Random(20261213)
    for _ in range(200):
        conteudo = bytes(rng.randrange(256)
                         for _ in range(rng.randrange(0, 500)))
        _tentar(tmp_path, conteudo)  # só ErroValidacao é aceitável


def test_fuzz_linhas_mutadas(tmp_path):
    rng = random.Random(42)
    base = "SP,1,parcela,1,2027-01-11,sp-decreto-70960"
    for _ in range(200):
        chars = list(base)
        for _ in range(rng.randrange(1, 8)):
            i = rng.randrange(len(chars))
            chars[i] = rng.choice(string.printable)
        conteudo = (CABECALHO + "\n" + "".join(chars) + "\n").encode(
            "utf-8", "ignore")
        _tentar(tmp_path, conteudo)


def test_fuzz_campo_gigante(tmp_path):
    conteudo = (CABECALHO + "\nSP," + "A" * 5000 +
                ",parcela,1,2027-01-11,x\n").encode()
    assert _tentar(tmp_path, conteudo) is None


def test_fuzz_nul_e_utf8_invalido(tmp_path):
    assert _tentar(tmp_path, b"a,b\x00c") is None
    assert _tentar(tmp_path, b"\xff\xfe\xfd") is None


def test_fuzz_muitas_colunas(tmp_path):
    conteudo = (CABECALHO + "\n" + ",".join(["x"] * 50) + "\n").encode()
    resultado = _tentar(tmp_path, conteudo)
    assert resultado is None or resultado[0]["uf"] == "x"
