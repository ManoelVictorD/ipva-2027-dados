"""Profundidade (auditoria frente 4/4): bordas de finance/validate/report
que a suíte original não cobria — validar_estados sem teste direto, TIR
negativa/fora de faixa, limites do ler_csv e XSS no relatório gerado.
"""

import json
import math
from datetime import date

import pytest

from ipva_2027_dados import report
from ipva_2027_dados.finance import (
    anualizar,
    parcelas_iguais,
    simular,
    tir_mensal,
    valor_cota_unica,
)
from ipva_2027_dados.validate import (
    ErroValidacao,
    ler_csv,
    validar_a_verificar,
    validar_calendario,
    validar_cenarios,
    validar_estados,
    validar_fontes,
)

D = date(2027, 1, 15)

# ---------------------------------------------------------------- finance


@pytest.mark.parametrize("desconto", [-0.01, 100, 150, math.nan, math.inf])
def test_cota_unica_desconto_fora_da_faixa(desconto):
    with pytest.raises(ValueError):
        valor_cota_unica(1000, desconto)


def test_cota_unica_imposto_zero_e_desconto_quase_100():
    assert valor_cota_unica(0, 15) == 0
    assert valor_cota_unica(1000, 99.99) == pytest.approx(0.1)


@pytest.mark.parametrize("n", [0, -3])
def test_parcelas_n_invalido(n):
    with pytest.raises(ValueError):
        parcelas_iguais(1000, n)


def test_parcelas_uma_so_e_desconto_zero():
    assert parcelas_iguais(1234.56, 1) == [1234.56]
    assert parcelas_iguais(900, 3, [0, 0, 0]) == [300, 300, 300]
    assert parcelas_iguais(0, 4) == [0, 0, 0, 0]


def test_parcelas_soma_preserva_total_sem_desconto():
    valores = parcelas_iguais(1000, 7)
    assert sum(valores) == pytest.approx(1000)


@pytest.mark.parametrize(
    ("datas", "valores"),
    [([], []), ([D], []), ([D, D], [100])],
)
def test_tir_fluxos_vazios_ou_desencontrados(datas, valores):
    with pytest.raises(ValueError):
        tir_mensal(D, 1000, datas, valores)


@pytest.mark.parametrize("cota", [0, -10, math.nan, math.inf])
def test_tir_cota_nao_positiva(cota):
    with pytest.raises(ValueError):
        tir_mensal(D, cota, [D], [1000])


@pytest.mark.parametrize("valor", [-1, math.nan, math.inf])
def test_tir_parcela_invalida(valor):
    with pytest.raises(ValueError):
        tir_mensal(D, 900, [D], [valor])


def test_tir_negativa_quando_parcelas_somam_menos_que_a_cota():
    # Parcelas com desconto maior que o da cota: VP(0) < cota, TIR < 0.
    datas = [date(2027, m, 15) for m in range(2, 8)]
    tir = tir_mensal(D, 1000, datas, [150] * 6)  # soma 900 < 1000
    assert tir < 0
    # Confere a definição: VP(tir) == cota (mês médio de 30,4375 dias).
    vp = sum(
        v / (1 + tir) ** (((d - D).days) / (365.25 / 12))
        for d, v in zip(datas, [150] * 6, strict=False)
    )
    assert vp == pytest.approx(1000, abs=1e-6)


def test_tir_confere_definicao_vp_igual_cota():
    datas = [date(2027, m, 15) for m in range(1, 11)]
    valores = [100] * 10
    tir = tir_mensal(datas[0], 920, datas, valores)
    vp = sum(
        v / (1 + tir) ** (((d - datas[0]).days) / (365.25 / 12))
        for d, v in zip(datas, valores, strict=False)
    )
    assert vp == pytest.approx(920, abs=1e-6)


def test_tir_fora_do_intervalo_de_busca():
    # Parcela única no mesmo dia da cota valendo mais que ela: o VP não
    # depende da taxa, não há TIR que iguale — erro, não número inventado.
    with pytest.raises(ValueError):
        tir_mensal(D, 900, [D], [1000])


def test_anualizar_negativa_e_grande():
    assert anualizar(-0.01) == pytest.approx(0.99**12 - 1)
    assert anualizar(1.0) == 4095.0


def test_simular_sem_parcelas_rejeita():
    with pytest.raises(ValueError):
        simular(1000, 10, D, [])


def test_simular_descontos_nas_parcelas_reduzem_custo():
    datas = [date(2027, m, 15) for m in range(1, 7)]
    sem = simular(1000, 10, datas[0], datas)
    com = simular(1000, 10, datas[0], datas, [5] * 6)
    assert com["total_parcelado"] == 950
    assert com["custo_efetivo_anual_pct"] < sem["custo_efetivo_anual_pct"]


def test_simular_campos_e_arredondamento():
    datas = [date(2027, 1, 15), date(2027, 2, 15), date(2027, 3, 15)]
    r = simular(999.999, 3, datas[0], datas)
    assert r["imposto_bruto"] == 1000.0
    assert r["n_parcelas"] == 3
    assert r["valor_parcela_media"] == round(999.999 / 3, 2)
    assert r["economia_avista"] == round(999.999 - 999.999 * 0.97, 2)


# --------------------------------------------------------------- validate

FONTE = {
    "fonte_id": "abc-def",
    "titulo": "t",
    "editor": "e",
    "url": "https://exemplo.gov.br/x",
    "data_publicacao": "2026-01-01",
    "data_acesso": "2026-12-13",
    "tipo": "ato",
}


def test_fontes_vazio_rejeitado():
    with pytest.raises(ErroValidacao):
        validar_fontes([])


@pytest.mark.parametrize("fid", ["AB", "a", "-abc", "a_b-c", "a" * 62, ""])
def test_fonte_id_fora_do_padrao(fid):
    with pytest.raises(ErroValidacao):
        validar_fontes([{**FONTE, "fonte_id": fid}])


@pytest.mark.parametrize(
    "url",
    [
        "https://",
        "javascript:alert(1)",
        "data:text/html,x",
        "https://exemplo.gov.br/a b",
        "https://exemplo.gov.br/<x>",
        "//exemplo.gov.br",
        "",
    ],
)
def test_fonte_url_invalida(url):
    with pytest.raises(ErroValidacao):
        validar_fontes([{**FONTE, "url": url}])


@pytest.mark.parametrize("campo", ["data_publicacao", "data_acesso"])
def test_fonte_data_invalida(campo):
    with pytest.raises(ErroValidacao):
        validar_fontes([{**FONTE, campo: "2026-02-30"}])


ESTADO = {
    "uf": "SP",
    "estado": "São Paulo",
    "aliquota_passeio_pct": "4",
    "aliquota_obs": "",
    "desconto_avista_pct": "3",
    "desconto_obs": "",
    "parcelas_max": "5",
    "parcelas_obs": "",
    "primeiro_vencimento": "2027-01-15",
    "ato_oficial": "Decreto X",
    "fonte_id": "abc-def",
}
FONTES = {"abc-def": FONTE}


def test_estado_valido_e_aliquota_vazia_ok():
    assert validar_estados([ESTADO], FONTES) == [ESTADO]
    # Alíquota em faixa (vazia) é aceita; desconto não.
    validar_estados([{**ESTADO, "aliquota_passeio_pct": ""}], FONTES)


@pytest.mark.parametrize(
    "mudanca",
    [
        {"uf": "XX"},
        {"uf": "sp"},
        {"fonte_id": "desconhecida"},
        {"desconto_avista_pct": ""},
        {"desconto_avista_pct": "100"},
        {"desconto_avista_pct": "-1"},
        {"desconto_avista_pct": "nan"},
        {"desconto_avista_pct": "inf"},
        {"desconto_avista_pct": "3,5"},
        {"aliquota_passeio_pct": "100"},
        {"parcelas_max": "25"},
        {"parcelas_max": "-1"},
        {"parcelas_max": "5.5"},
        {"parcelas_max": "cinco"},
        {"primeiro_vencimento": "15/01/2027"},
        {"ato_oficial": ""},
    ],
)
def test_estado_invalido_rejeitado(mudanca):
    with pytest.raises(ErroValidacao):
        validar_estados([{**ESTADO, **mudanca}], FONTES)


def test_estado_uf_duplicada_rejeitada():
    with pytest.raises(ErroValidacao):
        validar_estados([ESTADO, dict(ESTADO)], FONTES)


def test_estado_parcelas_fronteiras():
    validar_estados([{**ESTADO, "parcelas_max": "0"}], FONTES)
    validar_estados([{**ESTADO, "parcelas_max": "24"}], FONTES)


CAL = {
    "uf": "SP",
    "final_placa": "1",
    "modalidade": "parcela",
    "numero_parcela": "1",
    "data": "2027-01-10",
    "fonte_id": "f1",
}


@pytest.mark.parametrize(
    "mudanca",
    [
        {"data": "2026-11-30"},
        {"data": "2028-01-01"},
        {"numero_parcela": ""},
        {"numero_parcela": "a"},
        {"uf": "RJ"},
        {"fonte_id": "outra"},
        {"final_placa": "10"},
        {"final_placa": ""},
        {"modalidade": "parcela "},
    ],
)
def test_calendario_invalido_rejeitado(mudanca):
    with pytest.raises(ErroValidacao):
        validar_calendario([{**CAL, **mudanca}], {"f1": {}}, {"SP"})


def test_calendario_cota_unica_com_numero_rejeitado_e_sem_numero_ok():
    cota = {**CAL, "modalidade": "cota_unica_desconto", "numero_parcela": ""}
    validar_calendario([cota], {"f1": {}}, {"SP"})
    with pytest.raises(ErroValidacao):
        validar_calendario([{**cota, "numero_parcela": "1"}], {"f1": {}}, {"SP"})


def test_calendario_final_placa_todos_e_faixa_ok():
    validar_calendario([{**CAL, "final_placa": "todos"}], {"f1": {}}, {"SP"})
    validar_calendario([{**CAL, "final_placa": "1-2"}], {"f1": {}}, {"SP"})
    # Fronteiras do exercício 2027.
    validar_calendario([{**CAL, "data": "2026-12-01"}], {"f1": {}}, {"SP"})
    validar_calendario([{**CAL, "data": "2027-12-31"}], {"f1": {}}, {"SP"})


AV = {
    "uf": "AC",
    "estado": "Acre",
    "status": "SEM_CALENDARIO_CONFIRMADO",
    "motivo": "m",
    "fonte_consultada": "f",
    "data_consulta": "2026-12-13",
}


def test_a_verificar_sem_calendario_de_confirmada_conflita():
    with pytest.raises(ErroValidacao):
        validar_a_verificar([AV], {"AC"})


@pytest.mark.parametrize(
    "mudanca",
    [
        {"motivo": ""},
        {"fonte_consultada": ""},
        {"data_consulta": "ontem"},
        {"status": "sem_calendario_confirmado"},
    ],
)
def test_a_verificar_invalido_rejeitado(mudanca):
    with pytest.raises(ErroValidacao):
        validar_a_verificar([{**AV, **mudanca}], set())


def test_a_verificar_divergencia_de_confirmada_pode_constar():
    linha = {**AV, "uf": "SP", "status": "DIVERGENCIA_FINAL_8"}
    assert validar_a_verificar([linha], {"SP"}) == [linha]


CEN = {
    "uf": "SP",
    "cenario": "c",
    "grupo_representativo": "g",
    "data_cota_unica": "2027-01-10",
    "desconto_pct": "3",
    "datas_parcelas": "2027-01-10;2027-02-10",
    "descontos_parcelas_pct": "",
    "obs": "",
}


@pytest.mark.parametrize(
    "mudanca",
    [
        {"uf": "RJ"},
        {"desconto_pct": ""},
        {"desconto_pct": "100"},
        {"data_cota_unica": "10/01/2027"},
        {"datas_parcelas": "2027-02-10;2027-01-10"},
        {"datas_parcelas": ""},
        {"descontos_parcelas_pct": "1"},
        {"descontos_parcelas_pct": "1;200"},
        {"descontos_parcelas_pct": "1;"},
    ],
)
def test_cenario_invalido_rejeitado(mudanca):
    with pytest.raises(ErroValidacao):
        validar_cenarios([{**CEN, **mudanca}], {"SP"})


def test_cenario_com_descontos_ok():
    validar_cenarios([{**CEN, "descontos_parcelas_pct": "1;2"}], {"SP"})


# ---------------------------------------------------------------- ler_csv


def _csv(tmp_path, conteudo):
    p = tmp_path / "x.csv"
    if isinstance(conteudo, bytes):
        p.write_bytes(conteudo)
    else:
        p.write_text(conteudo, encoding="utf-8")
    return p


def test_ler_csv_so_cabecalho_retorna_vazio(tmp_path):
    assert ler_csv(_csv(tmp_path, "a,b\n"), ["a", "b"]) == []


def test_ler_csv_apara_espacos(tmp_path):
    linhas = ler_csv(_csv(tmp_path, "a,b\n  x  , y \n"), ["a", "b"])
    assert linhas == [{"a": "x", "b": "y"}]


def test_ler_csv_colunas_excedentes_e_faltantes(tmp_path):
    with pytest.raises(ErroValidacao):
        ler_csv(_csv(tmp_path, "a,b\n1,2,3\n"), ["a", "b"])
    with pytest.raises(ErroValidacao):
        ler_csv(_csv(tmp_path, "a,b\n1\n"), ["a", "b"])


def test_ler_csv_campo_no_teto_e_acima(tmp_path):
    ler_csv(_csv(tmp_path, "a\n" + "x" * 2000 + "\n"), ["a"])
    with pytest.raises(ErroValidacao):
        ler_csv(_csv(tmp_path, "a\n" + "x" * 2001 + "\n"), ["a"])


def test_ler_csv_arquivo_acima_de_5mb(tmp_path):
    with pytest.raises(ErroValidacao):
        ler_csv(_csv(tmp_path, b"a\n" + b"x" * 5_000_001), ["a"])


@pytest.mark.parametrize(
    "valor", ["=2+5", "+2+5", "@SUM(A1)", "|calc", "-2+5", "-abc", " =2+5", "\t@x"]
)
def test_ler_csv_formula_variantes(tmp_path, valor):
    with pytest.raises(ErroValidacao):
        ler_csv(_csv(tmp_path, f"a,b\n{valor},ok\n"), ["a", "b"])


@pytest.mark.parametrize("valor", ["-5", "-5.25", "2027-01-10", "a=b"])
def test_ler_csv_numero_negativo_e_texto_comum_ok(tmp_path, valor):
    assert ler_csv(_csv(tmp_path, f"a\n{valor}\n"), ["a"]) == [{"a": valor}]


# ----------------------------------------------------------------- report


def test_brl_e_pct_formatacao():
    assert report._brl(None) == "—"
    assert report._brl(0) == "R$ 0,00"
    assert report._brl(1234567.89) == "R$ 1.234.567,89"
    assert report._pct(15) == "15,00%"
    assert report._pct(0.5) == "0,50%"


def _metricas_hostis():
    return {
        "gerado_em": "2026-12-13<script>alert(1)</script>",
        "versao": "1.0.0",
        "agregados": {
            "ufs_confirmadas": 1,
            "ufs_a_verificar": 26,
            "desconto_maximo_pct": 15.0,
            "parcelas_maximo": 10,
            "maior_custo_efetivo_anual_pct": 100.0,
            "cenario_maior_custo": "<b>SP</b>",
        },
        "simulacoes": [
            {
                "uf": "<script>alert(1)</script>",
                "cenario": '"><img src=x>',
                "desconto_pct": 3.0,
                "n_parcelas": 5,
                "cota_unica": 970.0,
                "tir_mensal_pct": 1.0,
                "custo_efetivo_anual_pct": 12.0,
                "economia_veiculo_80k": None,
            }
        ],
        "estados": [
            {
                "uf": "SP",
                "estado": "<svg onload=alert(1)>",
                "aliquota_passeio_pct": "",
                "desconto_avista_pct": "3",
                "parcelas_max": "5",
                "primeiro_vencimento": "2027-01-15",
                "ato_oficial": "Decreto <b>X</b>",
            }
        ],
        "fontes": [
            {
                "titulo": "Fonte JS",
                "editor": "e",
                "url": "javascript:alert(1)",
                "data_publicacao": "2026-01-01",
                "data_acesso": "2026-12-13",
            },
            {
                "titulo": 'Fonte "aspas"',
                "editor": "e",
                "url": 'https://exemplo.gov.br/?q=" onclick="alert(1)',
                "data_publicacao": "2026-01-01",
                "data_acesso": "2026-12-13",
            },
        ],
    }


def test_render_escapa_xss_e_nao_linka_javascript(tmp_path, monkeypatch):
    (tmp_path / "data/processed").mkdir(parents=True)
    (tmp_path / "data/processed/metricas.json").write_text(
        json.dumps(_metricas_hostis()), encoding="utf-8"
    )
    monkeypatch.setattr(report, "RAIZ", tmp_path)
    html = report.render().read_text(encoding="utf-8")
    assert "<script" not in html
    assert "<svg" not in html
    assert "<img" not in html
    assert 'href="javascript:' not in html
    assert "&lt;script&gt;" in html
    # URL https com aspas sai escapada no atributo, sem quebrar o href.
    assert 'onclick="alert(1)"' not in html
    assert "&quot;" in html
    # Alíquota vazia vira o rótulo honesto, não número inventado.
    assert "faixa (ver obs)" in html
