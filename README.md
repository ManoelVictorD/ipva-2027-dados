# IPVA 2027 em dados

**Calendários do IPVA 2027 confirmados em fonte oficial, simulação à vista
vs parcelado com custo efetivo anualizado e comparação entre estados —
reproduzível com um comando, sem nenhuma data estimada.**

Demo: https://manoelvictord.github.io/ipva-2027-dados/

## Captura de tela

![Captura de tela da interface do projeto](tests/visual/baseline-1440.png)

## A dor

Todo dezembro, o motorista brasileiro enfrenta a mesma pergunta em 27
versões diferentes: pago o IPVA à vista com desconto ou parcelo? As
respostas circulam em tabelas copiadas de sites que misturam calendário
oficial, projeção do ano anterior e chute — sem dizer qual é qual. E o
desconto percentual, sozinho, não decide nada: 15% à vista contra 6
parcelas é uma conta; 3% contra 5 parcelas é outra completamente
diferente.

Este projeto separa o que está **confirmado em ato oficial** do que ainda
não foi publicado, e transforma o desconto em **custo efetivo
anualizado** — a taxa implícita de parcelar — para a decisão ser
comparável entre estados e contra o custo do seu dinheiro.

## O que tem aqui (foto de 13/12/2026)

- **9 UFs confirmadas** em ato oficial: SP, PR, GO, DF, RS, BA, ES, MS e
  SE — com alíquota de passeio, desconto à vista, parcelamento, calendário
  por final de placa (222 linhas) e fonte com data por estado.
- **18 UFs fora da vitrine** em `data/raw/a_verificar.csv`: sem calendário
  oficial localizado até a coleta (incluindo MG, RJ e SC, cujas resoluções
  ainda não haviam saído). Nenhuma data é projetada do padrão de 2026.
- **Simulação à vista vs parcelado** por cenário representativo, com TIR
  mensal e custo efetivo anualizado (dias reais entre vencimentos).

### Achados

| UF | Desconto à vista | Parcelas | Custo efetivo de parcelar |
|---|---|---|---|
| ES | 15% (abril) | 6x | **118,61% a.a.** |
| BA | 15% (até 12/02) | 5x | **104,49% a.a.** |
| MS | 15% (até 28/12/2026) | 5x | **92,39% a.a.** |
| DF | 10% (fevereiro) | 6x | 69,15% a.a. |
| BA | 8% (na 1ª cota) | 5x | 66,84% a.a. |
| PR | 6% (janeiro) | 5x | 46,61% a.a. |
| GO | 8% (até 15/01) | 10x | 25,53% a.a. |
| SP | 3% (janeiro) | 5x | 20,47% a.a. |
| RS | 3% antecipação (jan) | 6x | 10,32% a.a. |

- **Desconto grande + parcelamento curto = parcelar caríssimo.** Nos três
  estados com 15%, abrir mão da cota única custa mais de 90% ao ano em
  taxa implícita. Só compensa se o dinheiro da cota única custar mais que
  isso (rotativo, cheque especial).
- **Parcelamento longo dilui o desconto.** Goiás dá 8% mas parcela em até
  10x: o custo efetivo (25,53% a.a.) fica abaixo do Paraná, que dá só 6%
  em 5x (46,61% a.a.).
- **Alíquota pesa tanto quanto desconto.** Num veículo de R$ 80 mil, o
  imposto antes do desconto vai de R$ 1.520 (PR, 1,9%) a R$ 3.200 (SP, 4%).
  A economia da cota única nesse veículo vai de R$ 72 (RS, só antecipação)
  a R$ 360 (MS).
- **Sergipe é o caso extremo à parte:** sem parcelamento estadual sem
  juros divulgado, os 10% até 31/03 contra a cota sem desconto de abril
  equivalem a 260,66% a.a. — número real, mas não comparável a um
  parcelamento; está sinalizado assim na demo e no relatório.
- **O RS é o mais barato de parcelar** porque o desconto de antecipação
  também vale nas três primeiras parcelas — e isso sem contar Bom
  Motorista (até 15%) e Bom Cidadão (até 5%), que valem nos dois lados.

## Como reproduzir

```bash
pip install -r requirements-dev.txt
python scripts/build_dataset.py   # valida, simula, gera metricas.json + DuckDB
python scripts/analyze.py         # cross-check DuckDB x Polars
python scripts/render_dashboard.py
python scripts/render_report.py
python -m pytest -q               # 84 testes
```

Notebook executável: `notebooks/ipva-2027.ipynb`
(gerado por `scripts/make_notebook.py`).
Relatório estático sem JavaScript: `report/index.html`.

## Método

1. **Coleta com fonte e data por estado** (`data/raw/fontes.csv`): ato
   oficial (decreto/portaria/IN) ou comunicado da Secretaria da Fazenda;
   imprensa só quando reproduz o ato com número e data no Diário Oficial.
2. **Validação estrita** (`src/ipva_2027_dados/validate.py`): schema,
   UF válida, fonte existente, datas dentro do exercício, cobertura das
   27 UFs (confirmada ou a verificar, nunca as duas) e fuzzing do parser
   de CSV (entrada hostil, injeção de fórmula, colunas excedentes).
3. **Simulação** (`src/ipva_2027_dados/finance.py`): TIR mensal por
   bisseção sobre os dias reais; anualização (1+i)¹²−1; base de R$ 1.000
   de imposto + exemplo de veículo de R$ 80 mil onde a alíquota é um
   valor único confirmado.
4. **Cross-engine**: agregações refeitas em DuckDB e Polars; divergência
   quebra o build. O CI reconstrói do zero e compara com o
   `metricas.json` commitado.

## Limites (leia antes de usar)

- **Foto de 13/12/2026.** Estados publicam calendários ao longo de
  dezembro; as 18 UFs em `a_verificar.csv` entram quando o ato sair —
  este dataset não projeta datas.
- **Programas por comportamento fora da simulação-base**: Bom
  Motorista/Cidadão (RS), Nota Fiscal Goiana (GO) e similares só aumentam
  a vantagem da cota única onde se somam ao desconto.
- **Sem valores venais**: a simulação é sobre o imposto devido, não sobre
  o preço do veículo; o exemplo de R$ 80 mil é ilustrativo.
- **GO sem alíquota única** (faixa de 3,0% a 3,75% por potência): fora do
  exemplo de veículo, dentro da simulação por R$ 1.000.
- **Divergências registradas**, não escondidas: datas intermediárias do
  DF divergem entre fontes secundárias; a linha do final 8 da BA foi
  omitida por não aparecer completa na fonte (ver `a_verificar.csv`).
- Não é orientação fiscal. Confirme vencimento e valor na Secretaria da
  Fazenda do seu estado antes de pagar — e desconfie de boleto/Pix
  recebido por mensagem: as secretarias não enviam cobrança assim.

## Fontes (por estado, acesso em 13/12/2026)

| UF | Ato | Fonte |
|---|---|---|
| SP | Decreto nº 70.960/2026 (DOE 09/11/2026) | legislacao.fazenda.sp.gov.br |
| PR | Resolução SEFA nº 1.237/2026 (DOE-PR 02/12/2026) | fazenda.pr.gov.br |
| GO | Instrução Normativa nº 1.652/2026 (DOE-GO 01/12/2026) | agencia.go.gov.br |
| DF | Portaria SEEC nº 832/2026 (DODF 25/11/2026) | Secretaria de Economia do DF |
| RS | Calendário da Receita Estadual RS (dez/2026) | atendimento.receita.rs.gov.br |
| BA | Portaria Sefaz-BA nº 150/2026 (DOE-BA 10/12/2026) | Sefaz-BA via COAD |
| ES | Decreto nº 6530-R/2026 (DOE-ES 18/11/2026) | seg.es.gov.br |
| MS | Decreto nº 16.815/2026; Lei nº 6.654/2026 | Governo de MS |
| SE | Portaria Sefaz-SE nº 386/2026 (DOE-SE 24/11/2026) | sergipe.se.gov.br |

URLs completas e datas em `data/raw/fontes.csv`.

## Estrutura

```
data/raw/          CSVs coletados (confirmados, calendário, fontes, a_verificar)
data/processed/    metricas.json, simulacao.csv, ipva2027.duckdb (gerado)
src/               validação, simulação financeira, build, relatório
scripts/           build, análise, renders, notebook (1 comando cada)
docs/              demo GitHub Pages (preto-editorial + mostarda + branco)
report/            relatório estático sem JS
tests/             84 testes (parsing, finanças, agregações, fuzz, demo)
```

## Segurança

Ver `SECURITY.md` e `THREAT-MODEL.md`. CI com testes, Gitleaks
(configuração que estende o padrão), pip-audit, CodeQL, dependency
review, SBOM, zizmor, TruffleHog com verificação, ZAP baseline, Scorecard
e monitoramento de uptime — actions fixadas por SHA com `actions.lock`.

- **Canary token (A49):** tripwire de detecção — https://canarytokens.com/traffic/l0enav0s8mcm5date2xtldywa/index.html — se alguém acessar essa URL, um alerta vai para o e-mail de monitoramento do mantenedor. Tipo URL, nunca credencial; a URL nunca é acessada por nós.

## Licença

MIT — ver `LICENSE`. Dados de atos oficiais estaduais, de domínio público.


Matriz de camadas de testes (baseline A65): [docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md).

## Como usar

```bash
python3 -m pip install -r requirements.txt  # quando houver
```

Testes: rode a suíte do repositório antes de qualquer mudança (comando no `package.json`/CI). Contribuição: veja `CONTRIBUTING.md`.
