from datetime import date

import pytest

from ipva_2027_dados.finance import (
    anualizar,
    parcelas_iguais,
    simular,
    tir_mensal,
    valor_cota_unica,
)


def test_cota_unica_desconto():
    assert valor_cota_unica(1000, 15) == 850


def test_cota_unica_zero_desconto():
    assert valor_cota_unica(1000, 0) == 1000


def test_cota_unica_rejeita_desconto_100():
    with pytest.raises(ValueError):
        valor_cota_unica(1000, 100)


def test_cota_unica_rejeita_negativo():
    with pytest.raises(ValueError):
        valor_cota_unica(-1, 10)


def test_parcelas_iguais():
    assert parcelas_iguais(1000, 5) == [200] * 5


def test_parcelas_com_descontos():
    assert parcelas_iguais(600, 3, [3, 2, 1]) == [194, 196, 198]


def test_parcelas_rejeita_n_zero():
    with pytest.raises(ValueError):
        parcelas_iguais(1000, 0)


def test_parcelas_rejeita_descontos_desencontrados():
    with pytest.raises(ValueError):
        parcelas_iguais(1000, 3, [1, 2])


def test_tir_zero_sem_desconto_mesma_data():
    d = date(2027, 1, 15)
    assert tir_mensal(d, 1000, [d], [1000]) == 0.0


def test_tir_positiva_com_desconto():
    datas = [date(2027, m, 15) for m in range(1, 6)]
    tir = tir_mensal(datas[0], 970, datas, [200] * 5)
    assert 0.01 < tir < 0.02


def test_tir_rejeita_parcela_antes_da_cota():
    with pytest.raises(ValueError):
        tir_mensal(date(2027, 2, 1), 900, [date(2027, 1, 1)], [1000])


def test_anualizar():
    assert anualizar(0) == 0
    assert anualizar(0.01) == pytest.approx(0.126825, abs=1e-6)


def test_simular_es_15pct_6x():
    datas = [
        date(2027, 4, 1),
        date(2027, 5, 3),
        date(2027, 6, 3),
        date(2027, 7, 5),
        date(2027, 8, 5),
        date(2027, 9, 6),
    ]
    r = simular(1000, 15, datas[0], datas)
    assert r["cota_unica"] == 850
    assert r["economia_avista"] == 150
    assert r["custo_efetivo_anual_pct"] > 100


def test_simular_mais_parcelas_menor_custo():
    base = [date(2027, m, 15) for m in range(1, 6)]
    longo = [date(2027, m, 15) for m in range(1, 11)]
    curto = simular(1000, 8, base[0], base)
    comprido = simular(1000, 8, longo[0], longo)
    assert comprido["custo_efetivo_anual_pct"] < curto["custo_efetivo_anual_pct"]


def test_simular_desconto_maior_maior_custo():
    datas = [date(2027, m, 15) for m in range(1, 7)]
    assert (
        simular(1000, 15, datas[0], datas)["custo_efetivo_anual_pct"]
        > simular(1000, 3, datas[0], datas)["custo_efetivo_anual_pct"]
    )


# --- Auditoria 13/12: regressões I3 ---
import math as _math
from datetime import date as _date

import pytest as _pytest

from ipva_2027_dados.finance import parcelas_iguais as _pi
from ipva_2027_dados.finance import simular as _sim


def test_nan_e_infinito_rejeitados():
    datas = [_date(2027, 1, 10), _date(2027, 2, 10)]
    for valor in (_math.nan, _math.inf, -_math.inf):
        with _pytest.raises(ValueError):
            _sim(valor, 10, _date(2027, 1, 10), datas)
    with _pytest.raises(ValueError):
        _pi(1000, 2, [-50, 150])
    with _pytest.raises(ValueError):
        _pi(1000, 2, [_math.nan, 0])
