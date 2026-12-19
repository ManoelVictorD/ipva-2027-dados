"""Validação estrita dos CSVs de entrada (fuzz-friendly).

Regra do projeto: estado sem fonte oficial confirmada NÃO entra na
vitrine — vai para a_verificar.csv. Toda linha confirmada carrega
fonte_id presente em fontes.csv, com URL https e data de acesso.
"""

from __future__ import annotations

import csv
import re
from datetime import date
from pathlib import Path
from urllib.parse import urlparse

UFS = {
    "AC",
    "AL",
    "AP",
    "AM",
    "BA",
    "CE",
    "DF",
    "ES",
    "GO",
    "MA",
    "MT",
    "MS",
    "MG",
    "PA",
    "PB",
    "PR",
    "PE",
    "PI",
    "RJ",
    "RN",
    "RS",
    "RO",
    "RR",
    "SC",
    "SP",
    "SE",
    "TO",
}
MAX_LINHAS = 100_000
MAX_CAMPO = 2_000


class ErroValidacao(ValueError):
    pass


def ler_csv(caminho: Path, colunas: list[str]) -> list[dict]:
    texto = caminho.read_bytes()
    if len(texto) > 5_000_000:
        raise ErroValidacao(f"{caminho.name}: arquivo grande demais")
    try:
        decodificado = texto.decode("utf-8")
    except UnicodeDecodeError as exc:
        raise ErroValidacao(f"{caminho.name}: não é UTF-8") from exc
    if "\x00" in decodificado:
        raise ErroValidacao(f"{caminho.name}: contém NUL")
    leitor = csv.DictReader(decodificado.splitlines())
    if leitor.fieldnames != colunas:
        raise ErroValidacao(f"{caminho.name}: cabeçalho {leitor.fieldnames} != {colunas}")
    linhas = []
    for i, linha in enumerate(leitor, start=2):
        if i > MAX_LINHAS:
            raise ErroValidacao(f"{caminho.name}: linhas demais")
        if None in linha:  # colunas a mais que o cabeçalho (restkey)
            raise ErroValidacao(f"{caminho.name}:{i}: colunas excedentes")
        for _chave, valor in linha.items():
            if not isinstance(valor, str) or len(valor) > MAX_CAMPO:
                raise ErroValidacao(f"{caminho.name}:{i}: campo inválido")
            # Neutraliza injeção de fórmula em planilha. A checagem roda
            # sobre o valor já sem espaços das pontas: " =2+5" ou
            # "\t=2+5" virariam fórmula ao gravar o CSV processado.
            limpo = valor.strip()
            if limpo[:1] in ("=", "+", "@", "|") or (
                limpo[:1] == "-" and not re.fullmatch(r"-\d+(\.\d+)?", limpo)
            ):
                raise ErroValidacao(f"{caminho.name}:{i}: fórmula suspeita")
        linhas.append({k: v.strip() for k, v in linha.items()})
    return linhas


def _data(valor: str, ctx: str) -> date:
    try:
        return date.fromisoformat(valor)
    except ValueError as exc:
        raise ErroValidacao(f"{ctx}: data inválida {valor!r}") from exc


def _pct(valor: str, ctx: str, obrigatorio: bool = True):
    if valor == "":
        if obrigatorio:
            raise ErroValidacao(f"{ctx}: percentual vazio")
        return None
    try:
        numero = float(valor)
    except ValueError as exc:
        raise ErroValidacao(f"{ctx}: percentual não numérico {valor!r}") from exc
    if not 0 <= numero < 100:
        raise ErroValidacao(f"{ctx}: percentual fora de [0,100): {numero}")
    return numero


def validar_fontes(linhas: list[dict]) -> dict[str, dict]:
    fontes = {}
    for linha in linhas:
        fid = linha["fonte_id"]
        if not re.fullmatch(r"[a-z0-9][a-z0-9-]{2,60}", fid):
            raise ErroValidacao(f"fonte_id inválido: {fid!r}")
        if fid in fontes:
            raise ErroValidacao(f"fonte duplicada: {fid}")
        url = linha["url"]
        partes = urlparse(url)
        if partes.scheme != "https" or not partes.netloc or any(c in url for c in " \t\r\n\"'<>"):
            raise ErroValidacao(f"{fid}: URL inválida ou não https")
        _data(linha["data_publicacao"], fid)
        _data(linha["data_acesso"], fid)
        fontes[fid] = linha
    if not fontes:
        raise ErroValidacao("nenhuma fonte")
    return fontes


def validar_estados(linhas: list[dict], fontes: dict) -> list[dict]:
    vistos = set()
    for linha in linhas:
        uf = linha["uf"]
        if uf not in UFS:
            raise ErroValidacao(f"UF inválida: {uf!r}")
        if uf in vistos:
            raise ErroValidacao(f"UF duplicada nos confirmados: {uf}")
        vistos.add(uf)
        if linha["fonte_id"] not in fontes:
            raise ErroValidacao(f"{uf}: fonte_id desconhecida")
        _pct(linha["aliquota_passeio_pct"], uf, obrigatorio=False)
        _pct(linha["desconto_avista_pct"], uf)
        try:
            parcelas = int(linha["parcelas_max"])
        except ValueError as exc:
            raise ErroValidacao(f"{uf}: parcelas_max não inteiro") from exc
        if not 0 <= parcelas <= 24:
            raise ErroValidacao(f"{uf}: parcelas_max fora do plausível")
        _data(linha["primeiro_vencimento"], uf)
        if not linha["ato_oficial"]:
            raise ErroValidacao(f"{uf}: sem ato oficial citado")
    return linhas


MODALIDADES = {
    "parcela",
    "vencimento_sem_antecipacao",
    "cota_unica_sem_desconto",
    "cota_unica_desconto",
    "cota_unica_desconto_1pct",
    "cota_unica_desconto_2pct",
    "cota_unica_desconto_3pct",
    "cota_unica_desconto_8pct",
    "cota_unica_desconto_15pct",
}
STATUS_A_VERIFICAR = {
    "SEM_CALENDARIO_CONFIRMADO",
    "PARCIAL_SEM_DATAS",
    "DIVERGENCIA_DATAS_INTERMEDIARIAS",
    "DIVERGENCIA_FINAL_8",
    "ALIQUOTA_EM_FAIXA",
}


def validar_calendario(linhas: list[dict], fontes: dict, ufs_confirmadas: set) -> list[dict]:
    vistos = set()
    for linha in linhas:
        chave = (linha["uf"], linha["final_placa"], linha["modalidade"], linha["numero_parcela"])
        if chave in vistos:
            raise ErroValidacao(f"calendário duplicado: {chave}")
        vistos.add(chave)
        if linha["modalidade"] not in MODALIDADES:
            raise ErroValidacao(f"modalidade desconhecida: {linha['modalidade']!r}")
        if not re.fullmatch(r"(\d|\d-\d|todos)", linha["final_placa"]):
            raise ErroValidacao(f"final_placa inválido: {linha['final_placa']!r}")
        if linha["uf"] not in ufs_confirmadas:
            raise ErroValidacao(f"calendário de UF não confirmada: {linha['uf']}")
        if linha["fonte_id"] not in fontes:
            raise ErroValidacao("calendário com fonte desconhecida")
        d = _data(linha["data"], "calendario")
        if not (date(2026, 12, 1) <= d <= date(2027, 12, 31)):
            raise ErroValidacao(f"data fora do exercício 2027: {d}")
        if linha["modalidade"] == "parcela":
            if not linha["numero_parcela"].isdigit():
                raise ErroValidacao("parcela sem número")
        elif linha["numero_parcela"] != "":
            raise ErroValidacao("cota única com número de parcela")
    return linhas


def validar_a_verificar(linhas: list[dict], ufs_confirmadas: set) -> list[dict]:
    for linha in linhas:
        uf = linha["uf"]
        if uf not in UFS:
            raise ErroValidacao(f"UF inválida em a_verificar: {uf!r}")
        if linha["status"] not in STATUS_A_VERIFICAR:
            raise ErroValidacao(f"status desconhecido: {linha['status']!r}")
        # Divergências de UF confirmada podem constar; calendário não.
        if linha["status"].startswith("SEM_") and uf in ufs_confirmadas:
            raise ErroValidacao(f"{uf} confirmado e sem calendário ao mesmo tempo")
        if not linha["motivo"] or not linha["fonte_consultada"]:
            raise ErroValidacao(f"{uf}: a_verificar sem motivo/fonte")
        _data(linha["data_consulta"], uf)
    return linhas


def validar_cenarios(linhas: list[dict], ufs_confirmadas: set) -> list[dict]:
    for linha in linhas:
        if linha["uf"] not in ufs_confirmadas:
            raise ErroValidacao(f"cenário de UF não confirmada: {linha['uf']}")
        cota = _data(linha["data_cota_unica"], linha["uf"])
        _pct(linha["desconto_pct"], linha["uf"])
        datas = [_data(d, linha["uf"]) for d in linha["datas_parcelas"].split(";")]
        if any(d < cota for d in datas):
            raise ErroValidacao(f"{linha['uf']}: parcela antes da cota única")
        if any(b <= a for a, b in zip(datas, datas[1:], strict=False)):
            raise ErroValidacao(f"{linha['uf']}: datas de parcelas não crescentes")
        if linha["descontos_parcelas_pct"]:
            descontos = linha["descontos_parcelas_pct"].split(";")
            if len(descontos) != len(datas):
                raise ErroValidacao(f"{linha['uf']}: descontos desencontrados")
            for d in descontos:
                _pct(d, linha["uf"])
    return linhas


COLUNAS = {
    "fontes.csv": ["fonte_id", "titulo", "editor", "url", "data_publicacao", "data_acesso", "tipo"],
    "estados_confirmados.csv": [
        "uf",
        "estado",
        "aliquota_passeio_pct",
        "aliquota_obs",
        "desconto_avista_pct",
        "desconto_obs",
        "parcelas_max",
        "parcelas_obs",
        "primeiro_vencimento",
        "ato_oficial",
        "fonte_id",
    ],
    "calendario.csv": ["uf", "final_placa", "modalidade", "numero_parcela", "data", "fonte_id"],
    "a_verificar.csv": ["uf", "estado", "status", "motivo", "fonte_consultada", "data_consulta"],
    "simulacao_cenarios.csv": [
        "uf",
        "cenario",
        "grupo_representativo",
        "data_cota_unica",
        "desconto_pct",
        "datas_parcelas",
        "descontos_parcelas_pct",
        "obs",
    ],
}


def validar_tudo(raw: Path) -> dict:
    dados = {nome: ler_csv(raw / nome, cols) for nome, cols in COLUNAS.items()}
    fontes = validar_fontes(dados["fontes.csv"])
    estados = validar_estados(dados["estados_confirmados.csv"], fontes)
    ufs = {e["uf"] for e in estados}
    validar_calendario(dados["calendario.csv"], fontes, ufs)
    validar_a_verificar(dados["a_verificar.csv"], ufs)
    validar_cenarios(dados["simulacao_cenarios.csv"], ufs)
    sem_calendario = {
        linha["uf"]
        for linha in dados["a_verificar.csv"]
        if linha["status"].startswith(("SEM_", "PARCIAL"))
    }
    if ufs & sem_calendario:
        raise ErroValidacao("UF confirmada também está sem calendário")
    if ufs | sem_calendario != UFS:
        faltam = sorted(UFS - (ufs | sem_calendario))
        raise ErroValidacao(f"UFs sem classificação: {faltam}")
    resultado: dict = {**dados, "fontes_dict": fontes}
    return resultado
