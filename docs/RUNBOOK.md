# Runbook de operação: IPVA 2027 em Dados

Superfície: análise de dados em Python com dashboard estático em
docs/ publicado no GitHub Pages, relatório em report/ e dados
versionados em data/.

## Subida e saúde

Comandos reais do repo, na ordem:

- `python scripts/build_dataset.py`
- `python scripts/analyze.py`
- `python scripts/render_dashboard.py`
- `python scripts/render_report.py`
- `python -m pytest -q`

Saúde confirmada quando: a suíte passa, o dashboard e o relatório
abrem como o usuário vê, com console limpo, e os números exibidos
batem com a base versionada em data/.

## Sintomas e primeiros sinais

- Dashboard ou relatório publicado fora do ar, tela branca ou
  gráfico vazio.
- Alíquota, valor ou contagem diferente da base versionada: sintoma
  mais grave, porque o número é o produto.
- Dado velho com site no ar: falha silenciosa, conferir frescor.
- Alerta de uptime ou CI vermelho no HEAD publicado.

## Onde olhar: logs, métricas e health

- Actions do repo: ci.yml, pages.yml, uptime.yml, elevacao-esp.yml,
  frescor-dados e mutacao.yml quando presentes.
- Console do navegador na página publicada, em janela anônima.
- Suite local e orçamento de performance antes de qualquer correção:
  `node scripts/performance-budget.mjs` e
  `node scripts/design-lint.mjs`.
- Alerta nunca fecha por silêncio: só fecha com a recuperação
  verificada ao vivo, do mesmo jeito que um usuário veria.

## Diagnóstico passo a passo

1. Reproduza o número a partir de data/ com build_dataset.py e
   analyze.py e compare com o exibido no dashboard e no README.
2. Confira se o defeito está no dado, na análise ou na publicação,
   comparando o HEAD publicado com o último HEAD verde.
3. Registre HEAD, horário, sintoma reproduzido e o que já foi
   tentado, sem expor dado pessoal.

## Mitigação e rollback

- Publicação quebrada: rollback para a última versão boa pelo
  procedimento de docs/ROLLBACK.md e investigação com o site de pé.
- Número errado no ar: corrija e republique na mesma passada,
  registre no CHANGELOG o período afetado.
- Falha de segurança: contenha, corrija com teste de regressão e
  registre no CHANGELOG.
- Rollback não é correção: a causa volta como item rastreado com
  teste de regressão antes de republicar.

## Escalação e contatos

- Dono do projeto: Manoel Victor Duarte. Número errado no ar,
  suspeita de segurança e página imediata sobem para ele na hora,
  com sintoma, horário, HEAD publicado e o que já foi tentado.
- Quem detectar abre issue no repositório como registro único do
  incidente até o fechamento.
- Suspeita de segurança segue também SECURITY.md e
  INCIDENT-RESPONSE.md.

## Pós-incidente

Sem culpa e na mesma passada: causa, impacto com horário de início
e fim, correção aplicada, teste de regressão que reprova o defeito
antigo e trava nova no checklist ou no CI quando o defeito puder
voltar. Se o runbook não cobriu o caso, ele é atualizado no mesmo
commit da correção.
