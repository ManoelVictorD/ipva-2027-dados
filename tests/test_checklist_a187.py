"""ESP-14 QA (A187, 28/12/2026): teste baseado em lista de verificação.

ISTQB CTFL v4.0, seção 4.4.3. Regra central: simulação à vista.
Lista: desconto reduz a cota única; economia fecha com o imposto bruto;
parcelas somam o total parcelado; desconto maior gera custo efetivo maior;
desconto de 100 por cento é recusado; imposto negativo é recusado.
Cobertura declarada: 6 itens da lista, todos exercitados abaixo.
"""

from datetime import date

import pytest

from ipva_2027_dados.finance import simular, valor_cota_unica

DATAS = [date(2027, m, 15) for m in range(1, 6)]


def test_lista_de_verificacao_da_simulacao():
    s = simular(1000, 15, DATAS[0], DATAS)
    maior = simular(1000, 20, DATAS[0], DATAS)
    assert s["cota_unica"] == 850
    assert s["cota_unica"] + s["economia_avista"] == s["imposto_bruto"]
    assert s["total_parcelado"] == 1000 and s["n_parcelas"] == 5
    assert maior["custo_efetivo_anual_pct"] > s["custo_efetivo_anual_pct"]
    with pytest.raises(ValueError):
        valor_cota_unica(1000, 100)
    with pytest.raises(ValueError):
        valor_cota_unica(-1, 10)
