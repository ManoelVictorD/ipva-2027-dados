"""Relatório estático (report/index.html) gerado das métricas.

Sem JavaScript, sem requisição externa, CSP via meta (sem
frame-ancestors — baseline A39: diretiva só de header nunca vai à meta).
"""
from __future__ import annotations

import html
import json
from pathlib import Path

RAIZ = Path(__file__).resolve().parents[2]


def _brl(v) -> str:
    if v is None:
        return "—"
    return "R$ " + f"{v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")


def _pct(v) -> str:
    return f"{v:.2f}".replace(".", ",") + "%"


def render() -> Path:
    m = json.loads((RAIZ / "data/processed/metricas.json")
                   .read_text(encoding="utf-8"))
    a = m["agregados"]
    linhas_sim = "".join(
        "<tr>"
        f"<td>{html.escape(s['uf'])}</td><td>{html.escape(s['cenario'])}</td>"
        f"<td>{_pct(s['desconto_pct'])}</td><td>{s['n_parcelas']}</td>"
        f"<td>{_brl(s['cota_unica'])}</td>"
        f"<td>{_pct(s['tir_mensal_pct'])} a.m.</td>"
        f"<td><strong>{_pct(s['custo_efetivo_anual_pct'])} a.a.</strong></td>"
        f"<td>{_brl(s['economia_veiculo_80k'])}</td></tr>"
        for s in m["simulacoes"])
    linhas_est = "".join(
        "<tr>"
        f"<td>{html.escape(e['uf'])}</td><td>{html.escape(e['estado'])}</td>"
        f"<td>{html.escape(e['aliquota_passeio_pct'] or 'faixa (ver obs)')}</td>"
        f"<td>{html.escape(e['desconto_avista_pct'])}%</td>"
        f"<td>{html.escape(e['parcelas_max'])}</td>"
        f"<td>{html.escape(e['primeiro_vencimento'])}</td>"
        f"<td>{html.escape(e['ato_oficial'])}</td></tr>"
        for e in m["estados"])
    def _fonte_li(f):
        titulo = html.escape(f["titulo"])
        # Defesa em profundidade: só vira link se for https; qualquer
        # outro esquema (ex.: javascript:) sai como texto puro.
        if f["url"].startswith("https://"):
            titulo = (f'<a href="{html.escape(f["url"], quote=True)}">'
                      f'{titulo}</a>')
        return (f"<li>{titulo} — {html.escape(f['editor'])}, "
                f"publicado em {html.escape(f['data_publicacao'])}, "
                f"acessado em {html.escape(f['data_acesso'])}</li>")

    fontes = "".join(_fonte_li(f) for f in m["fontes"])
    doc = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline'; img-src 'self' data:; base-uri 'none'; form-action 'none'">
<title>IPVA 2027 em dados — relatório</title>
<style>
body{{font-family:Georgia,serif;background:#fff;color:#111;margin:0}}
header{{background:#111;color:#fff;padding:2.5rem 1.25rem}}
header h1{{margin:0;font-size:2.2rem}} header h1 span{{color:#e3b505}}
main{{max-width:62rem;margin:0 auto;padding:1.5rem 1.25rem 3rem}}
table{{border-collapse:collapse;width:100%;font-size:.92rem;margin:1rem 0}}
th{{background:#111;color:#e3b505;text-align:left;padding:.5rem}}
td{{border-bottom:1px solid #ddd;padding:.45rem .5rem}}
.kpis{{display:flex;gap:1rem;flex-wrap:wrap}}
.kpi{{border:2px solid #111;padding:1rem;min-width:10rem}}
.kpi b{{font-size:1.8rem;display:block}}
.aviso{{border-left:6px solid #e3b505;background:#fffbe8;padding:1rem}}
</style>
</head>
<body>
<header><h1>IPVA <span>2027</span> em dados</h1>
<p>Calendários confirmados em fonte oficial até {html.escape(m['gerado_em'])} —
{a['ufs_confirmadas']} UFs na vitrine, {a['ufs_a_verificar']} aguardando
publicação oficial (fora da análise, sem estimativa).</p></header>
<main>
<section class="kpis">
<div class="kpi"><b>{a['ufs_confirmadas']}</b>UFs confirmadas</div>
<div class="kpi"><b>{_pct(a['desconto_maximo_pct'])}</b>maior desconto à vista</div>
<div class="kpi"><b>{a['parcelas_maximo']}x</b>maior parcelamento</div>
<div class="kpi"><b>{_pct(a['maior_custo_efetivo_anual_pct'])} a.a.</b>
custo efetivo de parcelar ({html.escape(a['cenario_maior_custo'])})</div>
</section>
<h2>À vista vs parcelado: o custo de abrir mão do desconto</h2>
<p>Simulação por R$ 1.000 de imposto. A TIR mensal iguala o valor presente
das parcelas à cota única com desconto; anualizada, é o custo efetivo de
parcelar. A última coluna traduz o desconto para um veículo de
R$ 80.000 (onde a alíquota de passeio é um valor único confirmado).</p>
<table><thead><tr><th>UF</th><th>Cenário</th><th>Desconto</th><th>Parcelas</th>
<th>Cota única (R$ 1.000)</th><th>TIR</th><th>Custo efetivo</th>
<th>Economia em veículo de R$ 80 mil</th></tr></thead>
<tbody>{linhas_sim}</tbody></table>
<h2>Estados confirmados</h2>
<table><thead><tr><th>UF</th><th>Estado</th><th>Alíquota passeio (%)</th>
<th>Desconto à vista</th><th>Parcelas máx.</th><th>1º vencimento</th>
<th>Ato oficial</th></tr></thead><tbody>{linhas_est}</tbody></table>
<div class="aviso"><h3>Leitura honesta</h3>
<p>Desconto grande com parcelamento curto (ES, MS, BA) torna parcelar
caríssimo em taxa anualizada — mas a decisão real compara esse custo com
o custo do seu dinheiro: quem pagaria no rotativo do cartão deve
parcelar com o estado mesmo assim. Programas por comportamento
(Bom Motorista/Cidadão no RS, Nota Fiscal Goiana em GO) ficam fora da
simulação-base e só aumentam a vantagem da cota única onde se somam.</p></div>
<h2>Fontes</h2><ul>{fontes}</ul>
<p>Dataset v{html.escape(m['versao'])} · gerado em
{html.escape(m['gerado_em'])} · reproduzível com
<code>python scripts/build_dataset.py</code>.</p>
</main>
</body>
</html>
"""
    destino = RAIZ / "report" / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(doc, encoding="utf-8")
    return destino
