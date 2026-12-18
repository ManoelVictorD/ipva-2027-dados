#!/usr/bin/env python3
"""Gera notebooks/ipva-2027.ipynb (executável de ponta a ponta)."""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def md(texto):
    return {"cell_type": "markdown", "metadata": {}, "source": texto.splitlines(keepends=True)}


def code(texto):
    return {
        "cell_type": "code",
        "execution_count": None,
        "metadata": {},
        "outputs": [],
        "source": texto.splitlines(keepends=True),
    }


nb = {
    "cells": [
        md(
            "# IPVA 2027 em dados\n\nCalendários **confirmados em fonte "
            "oficial** até 13/12/2026, simulação à vista vs parcelado e "
            "comparação entre estados. Estado sem calendário oficial "
            "publicado fica em `data/raw/a_verificar.csv` — fora da "
            "análise, nunca estimado."
        ),
        code(
            "import json, sys\nfrom pathlib import Path\n"
            "sys.path.insert(0, '../src')\n"
            "from ipva_2027_dados.build import build\n"
            "m = build()\nprint(m['agregados'])"
        ),
        md(
            "## Simulação: quanto custa abrir mão do desconto?\n\n"
            "Para cada cenário, a TIR mensal iguala o valor presente das "
            "parcelas à cota única com desconto; anualizada, é o custo "
            "efetivo de parcelar (por R$ 1.000 de imposto)."
        ),
        code(
            "for s in m['simulacoes']:\n"
            "    print(s['uf'], s['cenario'], "
            "f\"desconto {s['desconto_pct']}%, \"\n"
            "          f\"custo efetivo {s['custo_efetivo_anual_pct']}% a.a.\")"
        ),
        md("## Cross-check DuckDB x Polars"),
        code(
            "import duckdb, polars as pl\n"
            "df = pl.DataFrame(m['estados'])\n"
            "con = duckdb.connect(':memory:')\n"
            "con.register('e', df.to_arrow())\n"
            "print(con.execute('SELECT uf, desconto_avista_pct FROM e "
            "ORDER BY desconto_avista_pct DESC').fetchall())"
        ),
        md(
            "## Limites\n\nVer `README.md` (seção Limites) e "
            "`data/raw/a_verificar.csv`: 18 UFs sem calendário confirmado "
            "na data da coleta; programas de desconto por comportamento "
            "(Bom Motorista, Nota Fiscal etc.) fora da simulação-base."
        ),
    ],
    "metadata": {
        "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
        "language_info": {"name": "python", "version": "3.12"},
    },
    "nbformat": 4,
    "nbformat_minor": 5,
}
destino = RAIZ / "notebooks/ipva-2027.ipynb"
destino.write_text(json.dumps(nb, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("notebook gerado:", destino)
