"""Regressao AUD-04 CLS 23/12/2026: estado inicial so no JavaScript.

Erro medido localmente: CLS 0,115 em 430px e 0,065 em 320px, com
MAIN.wrap deslocando. Causa: a linha de meta do cabecalho nascia sem
versao e sem data e o script preenchia depois da primeira pintura,
quebrando a linha e empurrando o main; KPIs, grafico, opcoes e
tabelas tambem nasciam vazios. Correcao: estado inicial
pre-renderizado no HTML com os mesmos valores de data.js, que o
script re-renderiza identico. Este teste amarra o pre-renderizado ao
data.js: se a base mudar sem atualizar o HTML, reprova.
"""

import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]
HTML = (RAIZ / "docs/index.html").read_text(encoding="utf-8")
_bruto = (RAIZ / "docs/data.js").read_text(encoding="utf-8")
DADOS = json.loads(_bruto[_bruto.index("=") + 1 :].strip().rstrip(";"))


def _pct(valor):
    return f"{float(valor):,.2f}".replace(",", "X").replace(".", ",").replace("X", ".") + "%"


def test_meta_e_kpis_nascem_no_html_com_valores_do_dataset():
    agregados = DADOS["agregados"]
    ano, mes, dia = DADOS["gerado_em"].split("-")
    assert f"dataset v{DADOS['versao']}" in HTML
    assert f"gerado em {dia}/{mes}/{ano}" in HTML
    assert f'id="kpi-confirmadas">{agregados["ufs_confirmadas"]}<' in HTML
    assert f'id="kpi-averificar">{agregados["ufs_a_verificar"]}<' in HTML
    assert f'id="kpi-desconto">{_pct(agregados["desconto_maximo_pct"])}<' in HTML
    assert f'id="kpi-parcelas">{agregados["parcelas_maximo"]}x<' in HTML


def test_grafico_e_tabelas_nascem_preenchidos():
    assert "<tbody></tbody>" not in HTML
    assert 'viewBox="0 0 920 356"' in HTML
    # linhas: simulacoes + estados + calendario inicial (vazio) + a verificar
    esperado = (
        len(DADOS["simulacoes"]) + len(DADOS["estados"]) + 1 + len(DADOS["a_verificar"])
    )
    assert HTML.count("<tr><td") == esperado
    assert HTML.index("dataset v") < HTML.index('<script src="data.js">')
