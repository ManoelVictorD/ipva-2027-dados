import json
from pathlib import Path

from ipva_2027_dados.build import build

RAIZ = Path(__file__).resolve().parents[1]


def test_build_reproduzivel():
    m1 = build()
    texto1 = (RAIZ / "data/processed/metricas.json").read_text("utf-8")
    m2 = build()
    texto2 = (RAIZ / "data/processed/metricas.json").read_text("utf-8")
    assert texto1 == texto2
    assert m1["agregados"] == m2["agregados"]


def test_agregados():
    m = build()
    a = m["agregados"]
    assert a["ufs_confirmadas"] == 9
    assert a["ufs_a_verificar"] == 18
    assert a["desconto_maximo_pct"] == 15.0
    assert a["parcelas_maximo"] == 10


def test_simulacoes_ordenadas_por_custo():
    m = build()
    custos = [s["custo_efetivo_anual_pct"] for s in m["simulacoes"]]
    assert custos == sorted(custos, reverse=True)


def test_hashes_presentes():
    m = build()
    assert set(m["hashes_raw_sha256"]) == {
        "a_verificar.csv",
        "calendario.csv",
        "estados_confirmados.csv",
        "fontes.csv",
        "simulacao_cenarios.csv",
    }


def test_metricas_json_valido():
    build()
    m = json.loads((RAIZ / "data/processed/metricas.json").read_text("utf-8"))
    assert m["dataset"] == "ipva-2027-dados"
