from pathlib import Path

import pytest

from ipva_2027_dados.validate import (
    COLUNAS, ErroValidacao, ler_csv, validar_fontes, validar_tudo)

RAW = Path(__file__).resolve().parents[1] / "data" / "raw"


def test_dataset_real_valida():
    dados = validar_tudo(RAW)
    assert len(dados["estados_confirmados.csv"]) == 9


def test_todas_ufs_classificadas():
    dados = validar_tudo(RAW)
    confirmadas = {e["uf"] for e in dados["estados_confirmados.csv"]}
    sem = {l["uf"] for l in dados["a_verificar.csv"]
           if l["status"].startswith(("SEM_", "PARCIAL"))}
    assert len(confirmadas | sem) == 27
    assert not (confirmadas & sem)


def test_calendario_so_de_confirmadas():
    dados = validar_tudo(RAW)
    ufs = {e["uf"] for e in dados["estados_confirmados.csv"]}
    assert {l["uf"] for l in dados["calendario.csv"]} <= ufs


def test_fontes_https_com_datas():
    dados = validar_tudo(RAW)
    for f in dados["fontes.csv"]:
        assert f["url"].startswith("https://")
        assert f["data_acesso"] == "2026-12-13"


def test_fonte_duplicada_rejeitada():
    linha = {"fonte_id": "abc-def", "titulo": "t", "editor": "e",
             "url": "https://exemplo.gov.br", "data_publicacao": "2026-01-01",
             "data_acesso": "2026-12-13", "tipo": "ato"}
    with pytest.raises(ErroValidacao):
        validar_fontes([linha, dict(linha)])


def test_fonte_http_rejeitada():
    linha = {"fonte_id": "abc-def", "titulo": "t", "editor": "e",
             "url": "http://exemplo.gov.br", "data_publicacao": "2026-01-01",
             "data_acesso": "2026-12-13", "tipo": "ato"}
    with pytest.raises(ErroValidacao):
        validar_fontes([linha])


def test_cabecalho_errado_rejeitado(tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("a,b\n1,2\n", encoding="utf-8")
    with pytest.raises(ErroValidacao):
        ler_csv(p, COLUNAS["fontes.csv"])


def test_formula_planilha_rejeitada(tmp_path):
    p = tmp_path / "x.csv"
    p.write_text("fonte_id,titulo,editor,url,data_publicacao,data_acesso,tipo\n"
                 "abc-def,=SUM(1+1),e,https://x.gov.br,2026-01-01,2026-12-13,ato\n",
                 encoding="utf-8")
    with pytest.raises(ErroValidacao):
        ler_csv(p, COLUNAS["fontes.csv"])
