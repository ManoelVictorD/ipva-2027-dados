"""Testes antecipatórios (A109): metamórfico + golden + proveniência."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def _metricas():
    return json.loads((ROOT / "data/processed/metricas.json").read_text(encoding="utf-8"))


def test_golden_agregados_presentes():
    dados = _metricas()
    assert dados["gerado_em"]
    assert dados["agregados"]["ufs_confirmadas"] > 0


def test_metamorfico_desconto_entre_0_e_100():
    dados = _metricas()
    for sim in dados.get("simulacoes", []):
        assert 0 <= float(sim["desconto_pct"]) <= 100
        assert float(sim["custo_efetivo_anual_pct"]) >= 0


def test_proveniencia_estados_com_ato_oficial():
    dados = _metricas()
    for estado in dados.get("estados", []):
        assert estado.get("ato_oficial")
