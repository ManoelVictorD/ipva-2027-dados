from pathlib import Path

import pytest

from ipva_2027_dados.validate import COLUNAS, ErroValidacao, ler_csv, validar_fontes, validar_tudo

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"


def test_dataset_real_valida():
    dados = validar_tudo(RAW)
    assert len(dados["estados_confirmados.csv"]) == 9


def test_todas_ufs_classificadas():
    dados = validar_tudo(RAW)
    confirmadas = {e["uf"] for e in dados["estados_confirmados.csv"]}
    sem = {
        linha["uf"]
        for linha in dados["a_verificar.csv"]
        if linha["status"].startswith(("SEM_", "PARCIAL"))
    }
    assert len(confirmadas | sem) == 27
    assert not (confirmadas & sem)


def test_calendario_so_de_confirmadas():
    dados = validar_tudo(RAW)
    ufs = {e["uf"] for e in dados["estados_confirmados.csv"]}
    assert {linha["uf"] for linha in dados["calendario.csv"]} <= ufs


def test_fontes_https_com_datas():
    dados = validar_tudo(RAW)
    for f in dados["fontes.csv"]:
        assert f["url"].startswith("https://")
        assert f["data_acesso"] == "2026-12-13"


def test_fonte_duplicada_rejeitada():
    linha = {
        "fonte_id": "abc-def",
        "titulo": "t",
        "editor": "e",
        "url": "https://exemplo.gov.br",
        "data_publicacao": "2026-01-01",
        "data_acesso": "2026-12-13",
        "tipo": "ato",
    }
    with pytest.raises(ErroValidacao):
        validar_fontes([linha, dict(linha)])


def test_fonte_http_rejeitada():
    linha = {
        "fonte_id": "abc-def",
        "titulo": "t",
        "editor": "e",
        "url": "http://exemplo.gov.br",
        "data_publicacao": "2026-01-01",
        "data_acesso": "2026-12-13",
        "tipo": "ato",
    }
    with pytest.raises(ErroValidacao):
        validar_fontes([linha])


def test_cabecalho_errado_rejeitado(tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("a,b\n1,2\n", encoding="utf-8")
    with pytest.raises(ErroValidacao):
        ler_csv(p, COLUNAS["fontes.csv"])


def test_formula_planilha_rejeitada(tmp_path):
    p = tmp_path / "x.csv"
    p.write_text(
        "fonte_id,titulo,editor,url,data_publicacao,data_acesso,tipo\n"
        "abc-def,=SUM(1+1),e,https://x.gov.br,2026-01-01,2026-12-13,ato\n",
        encoding="utf-8",
    )
    with pytest.raises(ErroValidacao):
        ler_csv(p, COLUNAS["fontes.csv"])


# --- Auditoria 13/12: regressões I1/I2/I5 ---
import pytest as _pytest

from ipva_2027_dados.validate import ErroValidacao as _EV
from ipva_2027_dados.validate import ler_csv as _ler
from ipva_2027_dados.validate import validar_a_verificar as _vav
from ipva_2027_dados.validate import validar_calendario as _vc
from ipva_2027_dados.validate import validar_cenarios as _vce
from ipva_2027_dados.validate import validar_fontes as _vf


def test_formula_com_espaco_ou_tab_antes_e_rejeitada(tmp_path):
    for valor in (" =2+5", "\t=2+5", " @SUM(A1)", " |calc"):
        arq = tmp_path / "x.csv"
        arq.write_text(f"a,b\n{valor},ok\n", encoding="utf-8")
        with _pytest.raises(_EV):
            _ler(arq, ["a", "b"])


def test_calendario_modalidade_placa_e_duplicata():
    fonte = {"f1": {}}
    base = {
        "uf": "SP",
        "final_placa": "1",
        "modalidade": "parcela",
        "numero_parcela": "1",
        "data": "2027-01-10",
        "fonte_id": "f1",
    }
    with _pytest.raises(_EV):
        _vc([{**base, "modalidade": "qualquer_coisa", "numero_parcela": ""}], fonte, {"SP"})
    with _pytest.raises(_EV):
        _vc([{**base, "final_placa": "<script>alert(1)</script>"}], fonte, {"SP"})
    with _pytest.raises(_EV):
        _vc([base, dict(base)], fonte, {"SP"})


def test_a_verificar_uf_e_status_invalidos():
    linha = {
        "uf": "XX",
        "estado": "?",
        "status": "SEM_CALENDARIO_CONFIRMADO",
        "motivo": "m",
        "fonte_consultada": "f",
        "data_consulta": "2026-12-13",
    }
    with _pytest.raises(_EV):
        _vav([linha], set())
    with _pytest.raises(_EV):
        _vav([{**linha, "uf": "AC", "status": "QUALQUER"}], set())


def test_cenario_datas_duplicadas_ou_antes_da_cota():
    linha = {
        "uf": "SP",
        "cenario": "c",
        "grupo_representativo": "g",
        "data_cota_unica": "2027-01-10",
        "desconto_pct": "3",
        "datas_parcelas": "2027-01-10;2027-01-10",
        "descontos_parcelas_pct": "",
        "obs": "",
    }
    with _pytest.raises(_EV):
        _vce([linha], {"SP"})
    with _pytest.raises(_EV):
        _vce([{**linha, "datas_parcelas": "2027-01-05;2027-02-10"}], {"SP"})


def test_fonte_url_com_aspas_rejeitada():
    linha = {
        "fonte_id": "fonte-x",
        "titulo": "t",
        "editor": "e",
        "url": 'https://example.com" onclick="alert(1)',
        "data_publicacao": "2026-12-01",
        "data_acesso": "2026-12-13",
        "tipo": "oficial",
    }
    with _pytest.raises(_EV):
        _vf([linha])
