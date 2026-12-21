"""E2E front↔back + erro + idempotência — varredura semanal 2026-12-21.

Auditor fullstack/contratos estava defasado (veredito mantido sem
reexercício). Este teste exercita o contrato real ponta a ponta:
build (back) -> metricas.json -> docs/data.js (front) -> chaves que
docs/app.js consome; caminho de erro fail-closed; idempotência do
build e da renderização (rodar de novo não muda byte nenhum).
"""

import hashlib
import json
import math
import re
import subprocess
import sys
from datetime import date
from pathlib import Path

import pytest

from ipva_2027_dados.build import build
from ipva_2027_dados.finance import simular, valor_cota_unica
from ipva_2027_dados.validate import ErroValidacao, validar_tudo

RAIZ = Path(__file__).resolve().parents[1]
CHAVES_FRONT = (
    "versao",
    "gerado_em",
    "agregados",
    "estados",
    "simulacoes",
    "calendario",
    "fontes",
    "a_verificar",
    "valor_veiculo_exemplo",
)


def _dados_front() -> dict:
    texto = (RAIZ / "docs/data.js").read_text("utf-8")
    assert texto.startswith("window.DADOS = ")
    return json.loads(texto.removeprefix("window.DADOS = ").rstrip().removesuffix(";"))


def test_e2e_back_para_front_contrato_exato():
    metricas = build()
    subprocess.run(
        [sys.executable, "scripts/render_dashboard.py"],
        cwd=RAIZ,
        check=True,
        capture_output=True,
        text=True,
    )
    front = _dados_front()
    # Contrato: front recebe exatamente as chaves publicadas, com os
    # mesmos valores do back (nenhum número digitado à mão no meio).
    assert set(front) == set(CHAVES_FRONT)
    for chave in CHAVES_FRONT:
        assert front[chave] == metricas[chave], chave
    # app.js consome window.DADOS e index.html carrega data.js antes dele.
    app = (RAIZ / "docs/app.js").read_text("utf-8")
    assert "window.DADOS" in app
    index = (RAIZ / "docs/index.html").read_text("utf-8")
    assert index.index('src="data.js"') < index.index('src="app.js"')
    # Toda UF confirmada no front tem simulação correspondente no back.
    ufs_front = {e["uf"] for e in front["estados"]}
    ufs_sim = {s["uf"] for s in front["simulacoes"]}
    assert ufs_sim <= ufs_front
    assert front["agregados"]["ufs_confirmadas"] == len(ufs_front)


def test_e2e_erro_fail_closed_sem_saida_parcial(tmp_path):
    # Entrada financeira inválida reprova, nunca devolve número errado.
    for imposto, desconto in [(-1, 10), (1000, 100), (1000, -5), (math.inf, 10), (1000, math.nan)]:
        with pytest.raises(ValueError):
            valor_cota_unica(imposto, desconto)
    with pytest.raises(ValueError):
        simular(1000, 10, date(2027, 1, 10), [])
    # CSV bruto adulterado (UF inexistente) reprova na validação inteira.
    import shutil

    raw = tmp_path / "raw"
    shutil.copytree(RAIZ / "data/raw", raw)
    estados = raw / "estados_confirmados.csv"
    texto = estados.read_text("utf-8")
    estados.write_text(re.sub(r"\bSP\b", "XX", texto, count=1), "utf-8")
    with pytest.raises(ErroValidacao):
        validar_tudo(raw)


def test_e2e_idempotencia_build_e_render():
    def hash_arquivos() -> dict:
        return {
            nome: hashlib.sha256((RAIZ / nome).read_bytes()).hexdigest()
            for nome in ("data/processed/metricas.json", "docs/data.js")
        }

    build()
    subprocess.run(
        [sys.executable, "scripts/render_dashboard.py"],
        cwd=RAIZ,
        check=True,
        capture_output=True,
        text=True,
    )
    antes = hash_arquivos()
    build()
    subprocess.run(
        [sys.executable, "scripts/render_dashboard.py"],
        cwd=RAIZ,
        check=True,
        capture_output=True,
        text=True,
    )
    assert hash_arquivos() == antes
