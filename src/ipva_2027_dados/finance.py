"""Simulação financeira: cota única com desconto vs parcelamento.

O custo efetivo do parcelamento é a taxa interna de retorno (TIR) mensal
que iguala o valor presente das parcelas ao valor da cota única com
desconto. É o "juro implícito" de abrir mão do desconto: se a TIR
anualizada supera o rendimento do dinheiro parado, pagar à vista vence.

Datas entram pelo número real de dias (mês médio de 30,4375 dias).
"""
from __future__ import annotations

import math
from datetime import date

DIAS_MES = 365.25 / 12


def valor_cota_unica(imposto: float, desconto_pct: float) -> float:
    if not math.isfinite(imposto) or not math.isfinite(desconto_pct):
        raise ValueError("imposto/desconto não finitos")
    if imposto < 0:
        raise ValueError("imposto negativo")
    if not 0 <= desconto_pct < 100:
        raise ValueError("desconto fora de [0, 100)")
    return imposto * (1 - desconto_pct / 100)


def parcelas_iguais(imposto: float, n: int, descontos_pct=None) -> list[float]:
    if not math.isfinite(imposto):
        raise ValueError("imposto não finito")
    if imposto < 0:
        raise ValueError("imposto negativo")
    if n < 1:
        raise ValueError("número de parcelas inválido")
    base = imposto / n
    if descontos_pct is None:
        return [base] * n
    if len(descontos_pct) != n:
        raise ValueError("descontos por parcela não casam com n")
    for d in descontos_pct:
        if not math.isfinite(d) or not 0 <= d < 100:
            raise ValueError("desconto de parcela fora de [0, 100)")
    return [base * (1 - d / 100) for d in descontos_pct]


def _vp(taxa_mensal: float, fluxos: list[tuple[int, float]]) -> float:
    return sum(v / (1 + taxa_mensal) ** (dias / DIAS_MES) for dias, v in fluxos)


def tir_mensal(data_cota: date, valor_cota: float,
               datas: list[date], valores: list[float]) -> float:
    """Taxa mensal que iguala VP(parcelas) ao valor da cota única."""
    if len(datas) != len(valores) or not datas:
        raise ValueError("fluxos vazios ou desencontrados")
    if not math.isfinite(valor_cota) or valor_cota <= 0:
        raise ValueError("valor da cota deve ser positivo e finito")
    if any(not math.isfinite(v) or v < 0 for v in valores):
        raise ValueError("valores de parcela inválidos")
    fluxos = [((d - data_cota).days, v) for d, v in zip(datas, valores)]
    if any(dias < 0 for dias, _ in fluxos):
        raise ValueError("parcela antes da cota única")
    total = sum(v for _, v in fluxos)
    if abs(total - valor_cota) < 1e-9:
        return 0.0
    # Sem desconto e primeira parcela no mesmo dia: VP(0) > cota sempre
    # que houver desconto; a TIR é positiva. Bisseção robusta.
    lo, hi = -0.99, 10.0
    f_lo = _vp(lo, fluxos) - valor_cota
    f_hi = _vp(hi, fluxos) - valor_cota
    if f_lo * f_hi > 0:
        raise ValueError("TIR fora do intervalo de busca")
    for _ in range(200):
        mid = (lo + hi) / 2
        f_mid = _vp(mid, fluxos) - valor_cota
        if abs(f_mid) < 1e-10:
            return mid
        if (f_mid > 0) == (f_lo > 0):
            lo, f_lo = mid, f_mid
        else:
            hi = mid
    return (lo + hi) / 2


def anualizar(taxa_mensal: float) -> float:
    return (1 + taxa_mensal) ** 12 - 1


def simular(imposto: float, desconto_pct: float, data_cota: date,
            datas_parcelas: list[date], descontos_parcelas_pct=None) -> dict:
    cota = valor_cota_unica(imposto, desconto_pct)
    valores = parcelas_iguais(imposto, len(datas_parcelas),
                              descontos_parcelas_pct)
    tir = tir_mensal(data_cota, cota, datas_parcelas, valores)
    return {
        "imposto_bruto": round(imposto, 2),
        "cota_unica": round(cota, 2),
        "economia_avista": round(imposto - cota, 2),
        "n_parcelas": len(datas_parcelas),
        "valor_parcela_media": round(sum(valores) / len(valores), 2),
        "total_parcelado": round(sum(valores), 2),
        "tir_mensal_pct": round(tir * 100, 4),
        "custo_efetivo_anual_pct": round(anualizar(tir) * 100, 2),
    }
