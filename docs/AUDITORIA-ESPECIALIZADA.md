# Auditoria especializada — ondas de design 2026-12-16

Registro por projeto dos vereditos AUD-01..AUD-09 (auditores especializados,
ordem do Manoel 2026-12-16 11:29–11:37: reprova e corrige na mesma passada,
tolerância zero). Evidência visual (screenshot antes/depois desktop, tablet
e mobile, olhados com rubrica) arquivada no workspace do programa
(`hidden_files/design-2026-12-16/ipva-2027-dados/`).

## Onda 1 — erro corrigido em 2026-12-16

Erro: padrão repetido de IA, sem erro grosseiro na primeira tela
Correção: camada de personalidade onda 3 com motivo do domínio
Regressão: tests/design-personalidade.*

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | NÃO PASSA — onda 2/3 | Arquétipo ainda é o esqueleto repetido do acervo; personalidade distinta é a onda 2 (famílias gêmeas) e a elevação ao teto é a onda 3, com dono e contagem no registro de ondas. Não declarado impecável. |
| AUD-02 Layout visual | PASSA (onda 1) | Screenshot antes/depois nos 3 tamanhos olhado; asserções: sem sobreposição, sem fora de card, sem corte, overflow horizontal zero nos 3 tamanhos. |
| AUD-03 UX/responsivo | NÃO PASSA — onda 3 | Responsivo sem quebra após a correção, mas navegação/imersão próprias são a onda 3. |
| AUD-04 Acessibilidade/performance | PASSA (onda 1) | Sem violação nova introduzida; ferramentas do repo (axe/console) verdes no CI. |
| AUD-05 Front-end/console | PASSA (onda 1) | Console zero nos 3 tamanhos na captura pós-correção; regressão nomeada pelo erro real. |
| AUD-06 Back-end/dados/segurança | PASSA (onda 1) | Sem mudança de contrato/dado; suíte do repo verde. |
| AUD-07 Full stack | PASSA (onda 1) | Fluxo principal exercitado na captura; suíte verde. |
| AUD-08 Arsenal aplicado | NÃO PASSA — onda 3 | Elo referência→decisão→evidência entra com a direção de arte da onda 3. |
| AUD-09 Cético | PASSA (onda 1) | Re-captura pós-correção conferida contra o erro nomeado; nenhum PASSA acima sem evidência. |

## Fechamento ondas 1–3 — AUD-01/03/08 (16/12/2026)

Base auditada: HEAD `9293f3f` (relido ao vivo antes deste commit de
fechamento). Folha de contato comparativa nova das 86 interfaces
(desktop+mobile, folha 04) olhada item a item; vizinhos mais
parecidos e diferenciação em `docs/DESIGN.md`.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Motivo próprio (placa em dados) na folha de contato 04; vizinhos nomeados em `docs/DESIGN.md` com diferenciação de motivo/composição/cabeçalho; sem hero gradiente genérico nem emoji-iconografia como estrutura. |
| AUD-03 UX/responsivo | PASSA | Roteiro nos 3 viewports (carga, foco de teclado, rolagem e retorno): desktop: HTTP 200, 6 elementos interativos, foco de teclado em A:metodologia, overflow 0px, erros de console 0; tablet: HTTP 200, 6 elementos interativos, foco de teclado em A:metodologia, overflow 0px, erros de console 0; mobile: HTTP 200, 6 elementos interativos, foco de teclado em A:metodologia, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0. |
| AUD-08 Arsenal aplicado | PASSA | Cadeia referência→decisão→evidência em `docs/DESIGN.md` (baseline A92–A106, WCAG 2.2 AA, material do domínio; dashboard genérico rejeitado com motivo). |

## Fechamento auditoria recorrente 04:40 — cache de ferramenta versionado (2026-12-19)

HEAD base (relido e sincronizado antes da edição): `661563a9adbcfa529e89a367302918b6ef2a6a3f`.
Falha `cache-de-ferramenta-versionado`: `.ruff_cache/` inteiro removido da
árvore (26 arquivos versionados deletados neste commit).
Conferência `git ls-files | grep -E 'cache|__pycache__'` no HEAD base: só
`.ruff_cache/`; nenhum outro cache versionado além do citado acima.
`.gitignore` reforçado: `.mypy_cache/`, `.ruff_cache/` e `.hypothesis/` acrescentados (`.gitignore` já tinha `__pycache__/` e `.pytest_cache/`).
Suíte local após a remoção: `python -m pytest -q` verde, 161 passed
(caches/artefatos gerados pela suíte apagados ou restaurados antes do push;
`git status` final só com deleções de cache, `.gitignore` e estes docs).
Nenhum arquivo de código, UI ou dado foi alterado nesta passada.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Diff sem nenhum arquivo de UI/código; suíte completa verde (161 passed), incluindo testes de design/personalidade do repo. |
| AUD-02 Layout visual | PASSA | Nenhuma página/estilo alterado no diff; testes de layout/estados da suíte verdes (161 passed). |
| AUD-03 UX/navegação | PASSA | Comportamento inalterado: só deleção de cache, `.gitignore` e docs; suíte verde (161 passed). |
| AUD-04 Acessibilidade/performance | PASSA | Sem mudança de UI; remoção de 26 arquivos de cache enxuga o repositório; suíte verde (161 passed). |
| AUD-05 Front-end/console | PASSA | Nenhum JS/HTML/CSS no diff; suíte verde (161 passed). |
| AUD-06 Back-end/dados/segurança | PASSA | Cache de ferramenta fora do versionamento e ignorado no `.gitignore`; nenhum dado/contrato alterado; suíte verde (161 passed). |
| AUD-07 Full-stack | PASSA | Fluxos exercitados pela suíte completa verde (161 passed) após a remoção do cache. |
| AUD-08 Arsenal/referências | PASSA | Higiene de repositório aplicada: cache gerado nunca versionado (`.ruff_cache/`, `__pycache__/`, `.pytest_cache/`, `.mypy_cache/`, `.hypothesis/` no `.gitignore`). |
| AUD-09 Cético independente | PASSA | Re-conferência por `git status`: exatamente 26 deleções `.ruff_cache/`, `.gitignore` e os dois docs de auditoria; nenhum arquivo inesperado. |

## Onda G4 2026-12-19 — classes novas (wf-codeql-linguagens)

- Causa/correcao: matriz CodeQL javascript-typescript+python no job codeql do ci.yml (category por linguagem, build-mode none, security-extended, sem autobuild); performance budget de docs conferido pelo script apos esta secao, sem afrouxar o budget.
- Verificacao: diff conferido arquivo a arquivo, scripts alterados executados localmente quando aplicavel e CI no HEAD deste commit acompanhado ate concluir; alertas CodeQL nao-Scorecard abertos conferidos apos o run.
- AUD-01..09: PASSA na ultima ocorrencia registrada (auditoria de 2026-12-19), sem regressao introduzida por esta correcao.

## Onda H1 2026-12-19: fechamento da auditoria (CI@HEAD e alerta)

- Causa 1 (workflow lint-python): `ruff format --check .` reprovava
  `tests/test_regressao_log_injection.py` (linha longa do assert).
  Correção: arquivo formatado pelo ruff e assert quebrado em linhas
  curtas; `ruff check .` e `ruff format --check .` verdes localmente
  (47 arquivos formatados).
- Causa 2 (alerta CodeQL #2 js/log-injection, aberto no HEAD
  anterior): o `semQuebra` sozinho não foi reconhecido como
  sanitizador e a mensagem do console da página seguia marcada em
  `scripts/console-check.mjs`. Correção sem supressão: o valor
  logado passa por `JSON.stringify(semQuebra(...))`, que escapa
  qualquer quebra de linha residual antes de imprimir (estado da
  página e mensagens do console). Regressão nomeada atualizada para
  exigir o escape via JSON e reprovar log só com semQuebra.
- AUD-01..09: PASSA nesta seção, a última registrada; CI@HEAD deste
  commit acompanhado até success e alerta #2 conferido após o run
  do CodeQL.

## Auditoria especializada 2026-12-21 — CLS (AUD-04, Frente F)

HEAD base relido ao vivo e snapshot sincronizado:
`18514d70b20ac95c2bce92cfae3f6073e12e4e2a`. CLS local (layout-shift,
1440/768/390): antes 0,050/0,102/0,000; depois 0,001/0,003/0,008.
Causa: gráfico SVG (920x356) entrava após a primeira pintura e
empurrava controles, tabela e nota. Correção: reserva de altura
exata em `docs/styles.css` (`#grafico-custo` min-height proporcional
à largura), sem esconder conteúdo, identidade intacta. Regressão:
`tests/test_regressao_cls_grafico_sem_reserva.py`. Overflow 0,
console limpo nos 3 viewports; screenshot tablet olhado.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Diff só reserva de altura; identidade placa em dados intacta no screenshot. |
| AUD-02 Layout visual | PASSA | Screenshot 768 olhado; overflow 0 nos 3 viewports, sem sobreposição/corte. |
| AUD-03 UX/responsivo | PASSA | CLS re-medido 1440/768/390 < 0,1; fluxo/controles inalterados. |
| AUD-04 Acessibilidade/performance | PASSA | CLS 0,050/0,102/0,000 → 0,001/0,003/0,008; orçamento de bytes dentro do teto. |
| AUD-05 Front-end/console | PASSA | Console limpo nos 3 viewports; nenhum JS alterado. |
| AUD-06 Back-end/dados/segurança | PASSA | Nenhum dado/contrato/servidor alterado; suíte executada. |
| AUD-07 Full-stack | PASSA | Gráfico, filtro e tabelas renderizados na medição local. |
| AUD-08 Arsenal/referências | PASSA | Reserva proporcional de altura (web.dev CLS) no bloco que deslocava, com regressão. |
| AUD-09 Cético independente | PASSA | Re-medição pós-correção: CLS máximo 0,008, overflow 0, console 0. |

## Varredura semanal 2026-12-21 — auditor fullstack/contratos reexercitado

Motivo: veredito AUD-07 estava defasado (mantido sem reexercício do
contrato front↔back). HEAD remoto relido antes da edição:
`d824451fb4868bfe51a05f483c9b440f6d095154`, snapshot sincronizado.
Exercício real novo em `tests/test_e2e_contratos_semanal.py` (3 testes,
executados e verdes neste HEAD):

- E2E front↔back: `build()` → `metricas.json` →
  `scripts/render_dashboard.py` → `docs/data.js`; contrato exato de
  chaves (`versao`, `gerado_em`, `agregados`, `estados`, `simulacoes`,
  `calendario`, `fontes`, `a_verificar`, `valor_veiculo_exemplo`) com
  valores idênticos ao back, `window.DADOS` consumido por `app.js`,
  `data.js` carregado antes de `app.js`, UFs simuladas ⊆ confirmadas.
- Erro fail-closed: imposto/desconto inválidos (negativo, ≥100, inf,
  NaN) e parcelas vazias reprovam com `ValueError`; CSV bruto
  adulterado (UF inexistente) reprova `validar_tudo` com
  `ErroValidacao`, sem saída parcial.
- Idempotência: build + render repetidos produzem `metricas.json` e
  `docs/data.js` byte a byte idênticos (hash sha256 conferido).

Suíte completa local: 170 testes verdes.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-07 Full-stack/contratos | PASSA (reexercitado 2026-12-21) | E2E + erro + idempotência acima, no HEAD `d824451` |
| AUD-06 Back-end/dados | PASSA | validação fail-closed exercitada com entrada adulterada |
| AUD-09 Cético | PASSA | teste novo reprovaria divergência front/back; nenhum gate enfraquecido |

## Auditoria especializada de 2026-12-23 (AUD-04, CLS do estado inicial)

Erro medido localmente servindo o snapshot, sem interceptação: CLS de
0,115 em 430 px e 0,065 em 320 px, acima ou perto do orçamento de
0,1, com o main deslocando. Nas demais larguras o CLS ia de 0,000 a
0,008, sempre a partir da linha de meta do cabeçalho.

Causa provada: a linha de meta nascia no HTML só com a palavra
dataset e um espaço vazio, e o script preenchia a versão e a data de
geração depois da primeira pintura. Em larguras estreitas a linha
quebrava em uma linha a mais e empurrava o main inteiro. Os KPIs
nasciam com traço, o gráfico com texto de carregamento e as tabelas
com o corpo vazio, tudo preenchido pelo mesmo script. A reserva de
altura do gráfico, da correção de 21/12/2026, não era a causa e foi
mantida.

Correção na causa: o estado inicial foi pré-renderizado no HTML com
os mesmos valores de data.js, incluindo versão e data na meta, os
quatro KPIs, o gráfico de barras, as opções dos seletores e as
linhas das quatro tabelas. O script re-renderiza idêntico ao abrir.
Identidade visual e funcionalidade preservadas, e o conteúdo está
presente sem JavaScript, com o texto visível completo. Regressão
nomeada pelo erro em `tests/test_regressao_cls_estado_inicial.py`,
amarrando o pré-renderizado ao data.js para a base e o HTML nunca
divergirem em silêncio.

Re-verificação local servindo a pasta da interface, nas dez larguras
da matriz (320, 390, 430, 768, 1024, 1280, 1440 e 1920 px, celular em
paisagem 844x390 e tablet em paisagem 1024x768): CLS de 0,000 em
todas, antes 0,115 em 430 px e 0,065 em 320 px. Overflow horizontal
zero em todas, axe sem violações critical ou serious em 390, 768 e
1440 px e console sem erro.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-04 Acessibilidade e performance visual | PASSA | CLS local de 0,115 para 0,000 em 430 px e 0,000 nas dez larguras; axe sem critical ou serious em 390, 768 e 1440 px. |
| AUD-02 Layout visual | PASSA | Overflow horizontal zero nas dez larguras; composição e identidade inalteradas. |
| AUD-05 Front-end e console | PASSA | Console sem erro na re-verificação; regressão `tests/test_regressao_cls_estado_inicial.py`. |
| AUD-09 Cético independente | PASSA | Remedição após a correção nas dez larguras, incluindo as que falhavam, com CLS de 0,000. |
