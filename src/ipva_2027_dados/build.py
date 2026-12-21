"""Build reproduzível: valida os CSVs brutos, roda a simulação com
DuckDB + Polars (cross-check) e gera data/processed/ + metricas.json.

Um comando:  python scripts/build_dataset.py
"""

from __future__ import annotations

import csv
import hashlib
import json
from datetime import date
from pathlib import Path

from . import __version__
from .finance import simular
from .validate import validar_tudo

RAIZ = Path(__file__).resolve().parents[2]
RAW = RAIZ / "data" / "raw"
PROCESSED = RAIZ / "data" / "processed"
VALOR_VEICULO_EXEMPLO = 80_000.0
IMPOSTO_REFERENCIA = 1_000.0


def _simulacoes(dados: dict) -> list[dict]:
    estados = {e["uf"]: e for e in dados["estados_confirmados.csv"]}
    saida = []
    for c in dados["simulacao_cenarios.csv"]:
        datas = [date.fromisoformat(d) for d in c["datas_parcelas"].split(";")]
        descontos = (
            [float(d) for d in c["descontos_parcelas_pct"].split(";")]
            if c["descontos_parcelas_pct"]
            else None
        )
        r = simular(
            IMPOSTO_REFERENCIA,
            float(c["desconto_pct"]),
            date.fromisoformat(c["data_cota_unica"]),
            datas,
            descontos,
        )
        aliq = estados[c["uf"]]["aliquota_passeio_pct"]
        imposto_exemplo = VALOR_VEICULO_EXEMPLO * float(aliq) / 100 if aliq else None
        saida.append(
            {
                "uf": c["uf"],
                "estado": estados[c["uf"]]["estado"],
                "cenario": c["cenario"],
                "grupo_representativo": c["grupo_representativo"],
                "data_cota_unica": c["data_cota_unica"],
                "desconto_pct": float(c["desconto_pct"]),
                **r,
                "imposto_veiculo_80k": (round(imposto_exemplo, 2) if imposto_exemplo else None),
                "economia_veiculo_80k": (
                    round(imposto_exemplo * float(c["desconto_pct"]) / 100, 2)
                    if imposto_exemplo
                    else None
                ),
                "obs": c["obs"],
            }
        )
    saida.sort(key=lambda s: -s["custo_efetivo_anual_pct"])
    return saida


def _cross_check_duckdb_polars(dados: dict, simulacoes: list[dict]) -> dict:
    """Agregações refeitas em DuckDB e Polars; divergência quebra o build."""
    import duckdb
    import polars as pl

    estados = dados["estados_confirmados.csv"]
    df = pl.DataFrame(
        {
            "uf": [e["uf"] for e in estados],
            "desconto": [float(e["desconto_avista_pct"]) for e in estados],
            "parcelas": [int(e["parcelas_max"]) for e in estados],
        }
    )
    media_polars = df["desconto"].mean()
    con = duckdb.connect(":memory:")
    con.register("estados", df.to_arrow())
    linha = con.execute(
        "SELECT avg(desconto), max(desconto), max(parcelas) FROM estados"
    ).fetchone()
    assert linha is not None, "DuckDB não devolveu agregados dos estados"
    media_duck, max_desc, max_parc = linha
    if abs(media_polars - media_duck) > 1e-9:
        raise RuntimeError("DuckDB e Polars divergem na média de desconto")
    cal = dados["calendario.csv"]
    return {
        "ufs_confirmadas": len(estados),
        "ufs_a_verificar": len(
            {
                linha["uf"]
                for linha in dados["a_verificar.csv"]
                if linha["status"].startswith(("SEM_", "PARCIAL"))
            }
        ),
        "linhas_calendario": len(cal),
        "desconto_medio_pct": round(media_duck, 2),
        "desconto_maximo_pct": max_desc,
        "parcelas_maximo": max_parc,
        "cenario_maior_custo": simulacoes[0]["uf"],
        "maior_custo_efetivo_anual_pct": simulacoes[0]["custo_efetivo_anual_pct"],
        "cenario_menor_custo": simulacoes[-1]["uf"],
        "menor_custo_efetivo_anual_pct": simulacoes[-1]["custo_efetivo_anual_pct"],
    }


def build(gerado_em: str = "2026-12-13") -> dict:
    dados = validar_tudo(RAW)
    simulacoes = _simulacoes(dados)
    agregados = _cross_check_duckdb_polars(dados, simulacoes)
    PROCESSED.mkdir(parents=True, exist_ok=True)

    # DuckDB persistido (gerado, não commitado) para exploração.
    import duckdb

    db_path = PROCESSED / "ipva2027.duckdb"
    if db_path.exists():
        db_path.unlink()
    con = duckdb.connect(str(db_path))
    # Comandos literais de lista fechada (sem interpolação de nome de
    # tabela em SQL); o caminho do CSV vai parametrizado.
    comandos = {
        "estados_confirmados": "CREATE TABLE estados_confirmados AS SELECT * FROM read_csv_auto(?, header=true)",
        "calendario": "CREATE TABLE calendario AS SELECT * FROM read_csv_auto(?, header=true)",
        "fontes": "CREATE TABLE fontes AS SELECT * FROM read_csv_auto(?, header=true)",
        "a_verificar": "CREATE TABLE a_verificar AS SELECT * FROM read_csv_auto(?, header=true)",
    }
    for nome, comando in comandos.items():
        con.execute(comando, [str(RAW / (nome + ".csv"))])
    con.close()

    with open(PROCESSED / "simulacao.csv", "w", newline="", encoding="utf-8") as fh:
        campos = list(simulacoes[0].keys())
        w = csv.DictWriter(fh, fieldnames=campos, lineterminator="\n")
        w.writeheader()
        w.writerows(simulacoes)

    hashes = {}
    for nome in sorted(p.name for p in RAW.glob("*.csv")):
        hashes[nome] = hashlib.sha256((RAW / nome).read_bytes()).hexdigest()

    metricas = {
        "dataset": "ipva-2027-dados",
        "versao": __version__,
        "gerado_em": gerado_em,
        "valor_veiculo_exemplo": VALOR_VEICULO_EXEMPLO,
        "imposto_referencia_simulacao": IMPOSTO_REFERENCIA,
        "agregados": agregados,
        "estados": dados["estados_confirmados.csv"],
        "simulacoes": simulacoes,
        "calendario": dados["calendario.csv"],
        "fontes": dados["fontes.csv"],
        "a_verificar": dados["a_verificar.csv"],
        "hashes_raw_sha256": hashes,
    }
    (PROCESSED / "metricas.json").write_text(
        json.dumps(metricas, ensure_ascii=False, indent=2, sort_keys=True) + "\n", encoding="utf-8"
    )
    return metricas
