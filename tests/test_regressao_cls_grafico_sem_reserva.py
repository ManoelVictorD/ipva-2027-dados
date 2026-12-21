"""Regressao CLS 2026-12-21 (AUD-04): grafico sem reserva de altura.

Erro real: #grafico-custo nascia com o texto "carregando" (~50px) e o
SVG de 10 cenarios (viewBox 920x356) entrava depois da primeira
pintura, empurrando controles/tabela/nota: CLS local 0,050 (1440),
0,102 (768), 0 (390). Correcao: min-height com a altura final exata
do bloco em qualquer largura, sem esconder conteudo.
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[1]


def test_grafico_reserva_altura_final_exata():
    css = (RAIZ / "docs" / "styles.css").read_text(encoding="utf-8")
    assert "#grafico-custo{min-height:calc((min(64rem,100vw) - 2.5rem)*356/920 + 8px)}" in css


def test_reserva_acompanha_numero_de_cenarios():
    # A altura 356 = cenarios*34 + 16 (app.js: alturaLinha=34, +16).
    # Se o numero de simulacoes mudar, a reserva tem que mudar junto.
    bruto = (RAIZ / "docs" / "data.js").read_text(encoding="utf-8")
    dados = json.loads(bruto[bruto.index("=") + 1 :].strip().rstrip(";"))
    assert len(dados["simulacoes"]) * 34 + 16 == 356
    app = (RAIZ / "docs" / "app.js").read_text(encoding="utf-8")
    assert re.search(r"alturaLinha = 34", app)
