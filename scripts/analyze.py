#!/usr/bin/env python3
"""Análise cross-engine: DuckDB x Polars sobre data/processed/metricas.json."""
import json
import sys
from pathlib import Path

import duckdb
import polars as pl

RAIZ = Path(__file__).resolve().parents[1]
m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
sim = pl.DataFrame(m["simulacoes"])
con = duckdb.connect(":memory:")
con.register("sim", sim.to_arrow())
top = con.execute(
    "SELECT uf, custo_efetivo_anual_pct FROM sim "
    "ORDER BY custo_efetivo_anual_pct DESC LIMIT 3").fetchall()
print("Maiores custos efetivos de parcelar (DuckDB):", top)
print("Mediana do custo efetivo (Polars):",
      sim["custo_efetivo_anual_pct"].median())
assert top[0][0] == m["agregados"]["cenario_maior_custo"]
print("cross-engine OK")
