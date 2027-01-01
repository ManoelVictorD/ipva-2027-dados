# Especialistas por disciplina — ipva-2027-dados

Vereditos ESP-01–21 (A110/F93, ordens Manoel 2026-12-17 09:09 e 09:15) sobre a árvore
desta passada, amarrados ao HEAD base `7d939f3d738dcac5732a481c96738938f8e487df` (commit desta passada, HEAD final e
CI registrados no relatório do grupo 5 do fechamento total). Domínio: dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada.

Especialista aqui é profissional completo da disciplina: cada veredito prova repertório
(referência de elite citada e usada), método nomeado, critério verificável
(rubrica/threshold/ferramenta), ferramenta real executada e evidência bruta amarrada ao
HEAD. Veredito sem repertório/método/critério seria NÃO PASSA do próprio especialista;
divergência se resolve por evidência/critério da disciplina, nunca por média.
Departamento aplicável reprovado é corrigido na mesma frente até aprovar; N/A só por
superfície inexistente nomeada.

| ID | Departamento | Veredito | Referência → método/critério → decisão → evidência |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | referência de elite: Jobs-to-be-Done (Christensen) + Working Backwards (Amazon) → método/critério verificável: critérios de aceite verificáveis por dor real; nada sem usuário nomeado → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: suíte do repo + README de uso real; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-02 | Arquitetura de software | PASSA | referência de elite: Clean Architecture (Martin) + ADRs (Nygard) + arc42 → método/critério verificável: fronteiras explícitas, dependência apontando para o domínio, decisão registrada → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: estrutura do repo + docs/DESIGN.md; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-03 | UX/UI/design system | PASSA | referência de elite: awesome-design-systems + shadcn/ui (tokens) + Butterick (tipografia) → método/critério verificável: identidade própria do domínio, tokens CSS reais, hierarquia legível a 1440/768/390 → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: screenshots olhados nos 3 viewports + folha de contato do grupo; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-04 | Front-end | PASSA | referência de elite: web.dev (Core Web Vitals) + Motion (reduced-motion) → método/critério verificável: console-zero, estados carregando/vazio/erro exercitados, overflow horizontal zero → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: scripts/qa-visual.mjs no CI (Playwright); HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-05 | Back-end/API | N/A — superfície inexistente: sem API/serviço próprio (site estático) | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `7d939f3d738d` |
| ESP-06 | Dados/BI | PASSA | referência de elite: dbt/analytics engineering + data contracts → método/critério verificável: fonte, frescor e linhagem nomeados; agregado recalculável do bruto → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes de proveniência/golden dos dados; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-07 | Mobile | N/A — superfície inexistente: sem app mobile/PWA | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `7d939f3d738d` |
| ESP-08 | Desktop | N/A — superfície inexistente: sem desktop | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `7d939f3d738d` |
| ESP-09 | IoT/embarcado | N/A — superfície inexistente: sem firmware | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `7d939f3d738d` |
| ESP-10 | Cloud/DevOps/SRE | PASSA | referência de elite: Google SRE (SLI/SLO, error budget) + DORA → método/critério verificável: CI reprodutível, custo zero, deploy com rollback conhecido → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: workflows do HEAD verdes; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-11 | Segurança ofensiva | PASSA | referência de elite: OWASP WSTG + MITRE ATT&CK + abuso de domínio → método/critério verificável: abuse cases do domínio testados, não só checklist genérico → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes adversariais/fuzz da suíte; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-12 | Segurança defensiva/AppSec | PASSA | referência de elite: OWASP ASVS + CodeQL/Semgrep + pip-audit/npm audit → método/critério verificável: zero alerta aberto sem causa-raiz corrigida; segredo fora do repo → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: SAST/SCA no CI do HEAD; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-13 | Privacidade/LGPD/governança IA | PASSA | referência de elite: LGPD + NIST AI RMF + minimização por desenho → método/critério verificável: dado pessoal mínimo, finalidade nomeada, decisão automatizada explicável → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: revisão de superfície de dados do repo; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-14 | QA/testes | PASSA | referência de elite: matriz de camadas (unidade→E2E) + testes antecipatórios A109 → método/critério verificável: ≥2 técnicas reais (metamórfico/golden/combinatorial/proveniência), cobertura com ratchet → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: suíte completa + antecipatórios no CI; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5. resolução ESP-14 2026-12-21: 11 linhas GAP da MATRIZ-TESTES fechadas (11 teste novo no CI, 0 evidência existente citada, 0 N/A por superfície); matriz sem GAP. |
| ESP-15 | Performance | PASSA | referência de elite: web.dev budgets + medição antes/depois → método/critério verificável: budget numérico no CI, regressão reprova → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: perf-budget/elevação do repo; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-16 | Acessibilidade | PASSA | referência de elite: WCAG 2.2 AA + axe-core (Deque) → método/critério verificável: zero violação critical/serious nos 3 viewports, teclado e foco visível → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: axe no qa-visual (teto 0); HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-17 | Código limpo/higiene | PASSA | referência de elite: A107 + lint/type reais (ruff/mypy/tsc conforme stack) → método/critério verificável: sem monolito >800 sem justificativa, sem pendência órfã, dependência pinada → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: lint/typecheck no CI; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-18 | Documentação/DX | PASSA | referência de elite: Diátaxis + README executável → método/critério verificável: exemplo que roda como escrito, decisão e limite nomeados → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: README/docs conferidos contra o código; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-19 | Release/supply chain | PASSA | referência de elite: SLSA + SBOM (CycloneDX) + pinning com hash/lockfile → método/critério verificável: build reproduzível, rollback por revert, nenhuma dependência flutuante nova → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: lockfiles + workflows do HEAD; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-20 | Observabilidade/incidente | PASSA | referência de elite: Google SRE (postmortem sem culpa) + runbook → método/critério verificável: falha visível e acionável, nunca silenciosa; erro com recuperação na UI → decisão neste domínio (dataset IPVA 2027 com fonte oficial por UF; sem calendário confirmado, sem data estimada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: estados de erro exercitados no QA; HEAD base `7d939f3d738d`, commit e CI desta passada no relatório do grupo 5 |
| ESP-21 | Dados/ML/IA | N/A — superfície inexistente: sem ML/IA | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `7d939f3d738d` |

Reverificação: reauditoria mecânica `--only ipva-2027-dados` e CI do novo HEAD após o push;
divergência reabre o departamento na mesma frente (ciclo reprovar→corrigir→publicar→CI→reauditar).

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

## Adendo varredura semanal 2026-12-21 — fullstack/contratos

AUD-07/contratos reexercitados no HEAD remoto
`d824451fb4868bfe51a05f483c9b440f6d095154` (relido antes da edição):
E2E front↔back, erro fail-closed e idempotência executados em
`tests/test_e2e_contratos_semanal.py` (3 testes verdes; suíte 170/170).
Detalhe em `docs/AUDITORIA-ESPECIALIZADA.md`.

## Atualização ESP-12 (2026-12-21): Semgrep como segunda SAST

O Semgrep entrou no CI como segunda ferramenta de SAST ao lado do
CodeQL, no molde da frota: `pipx install semgrep==1.188.0` e
`semgrep scan --config auto --severity ERROR --error` com SARIF
enviado ao code scanning. Achado de severidade ERROR reprova o job.
Regras gratuitas do registro público, sem conta paga. Evidência: job
`semgrep` no workflow e CI verde no HEAD desta atualização.

## ESP-01 aplicado e verificado em 2026-12-25 (passada das 06:15, grupo E)

ESP-01 produto aplicado e verificado neste commit, filho direto do HEAD
base `f95f2ee2100108cca8fcb145714071a69e72f8fb` relido no remoto antes da edição. As sete práticas do
catálogo ESP-01, incluindo as inserções de 19 a 25/12, estão em
`docs/PRODUTO.md` com conteúdo específico deste produto: feature toggles
com ciclo de vida, árvore de oportunidade e solução com North Star
registrada sem telemetria afirmada, Kano hipotético sem amostra com as
classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3
ordenado, pré-mortem com dono, mapeamento de suposições com teste do
quadrante importante sem evidência e mapa de impacto com ator, impacto,
entregável e suposição testável. Nenhum número, usuário, métrica ou
amostra inventado: hipótese registrada como hipótese. Vereditos
existentes das demais disciplinas preservados sem alteração nesta passada.

## ESP-01 Produto: passada de 28/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `561f42dfa60aca489a7bf4bdca29e4a1a0975db4` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 28/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, as duas práticas que completam as nove do catálogo ESP-01 neste repo: teste de porta falsa com candidata específica do produto, ponto de entrada honesto, hipótese e limiar de decisão definidos antes da exposição, registro do resultado declarado como não executado até a janela rodar e retirada do artefato ao fim da janela; e sensibilidade de preço de Van Westendorp com conceito precificado e unidade de cobrança declarados antes da coleta, quatro perguntas abertas, respostas fora da ordem crescente contadas e tratadas por critério declarado, curvas acumuladas e faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal, com ponto de indiferença e ponto ótimo só como referência de percepção e decisão final cruzada com custo, margem e teste real de compra. Nenhum número, usuário, métrica, amostra ou preço inventado como fato; hipótese e estimativa registradas como tais. Vereditos existentes das demais disciplinas preservados sem alteração.

## A187 em 28/12/2026: ESP-08 a ESP-14

Calendários oficiais e cenários numéricos formam o material deste
repo, sem placa e sem proprietário. Electron não há (ESP-08 N/A),
firmware não há (ESP-09 N/A) e processo residente também não, por isso
o encerramento gracioso consta como decisão com números próprios no
docs/SLO.md (ESP-10 N/A fundamentado). Nenhuma entrada comanda
redirecionamento (ESP-11 N/A, busca registrada). Aplicado de verdade:
docs/BUILD-CONFIG.md ligado aos workflows do pipeline (ESP-12),
encarregado no PRIVACY.md pelo único canal já existente (ESP-13) e
lista de verificação de cota única, parcelas e custo efetivo em teste
novo (ESP-14).

## ESP-15 a ESP-21 (2026-12-29)

Vereditos desta passada:

- ESP-15, N/A: painel, fontes, metodologia e relatório foram
  varridos atrás de img, picture e fundo raster sem achar imagem de
  conteúdo; gráfico e tabela nascem dos dados. A captura da interface
  vive no README, então srcset e sizes não têm superfície na página.
- ESP-16, PASSA: cada página já anuncia título próprio, separando
  painel, fontes, metodologia e relatório na aba do navegador.
- ESP-17, PASSA: as cinco capturas vazias da QA visual, a do teste de
  caos e a do arquivo ilegível no check-links passaram a declarar no
  lugar por que seguir é correto, sem engolir falha em silêncio.
- ESP-18, PASSA: .env.example novo com CHROME_PATH, ESP14_ROOT,
  QA_SHOTS_DIR e CI, nenhum valor real; .gitignore protegendo .env e
  variantes, exceção apenas para o exemplo.
- ESP-19, PASSA conferido: job de dependency review restrito a
  pull_request no ci.yml, fail-on-severity high e action por SHA
  completo.
- ESP-20, PASSA: critério de chamado próprio gravado no docs/SLO.md,
  preso a alíquota e calendário estadual errados no ar.
- ESP-21, N/A: nenhum treino nem inferência; o painel trata dado
  oficial com validação determinística, e a menção a LLM no validador
  é regra de recusa, não modelo servido.

## ESP-01 Produto: passada de 30/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `7bd9219e019da9f97a9a55ddd846b37ffae8ec2f` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 30/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, a prática que faltava neste repo segundo a matriz da passada de 29/12/2026: análise conjunta de escolha com atributos e níveis reais do produto, combinações proibidas declaradas antes da coleta, tarefa repetida de escolha entre perfis completos com opção de nenhum, hipótese declarada, perfil e tamanho de amostra alvo como estimativa de coleta, utilidades parciais e importância relativa só após a coleta, simulação só dentro dos níveis testados e decisão cruzada com custo de entregar cada nível e teste real de compra ou uso. Registro declarado não executado e sem coleta até 30/12/2026; nenhum número, usuário, métrica, demanda ou preço inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto: passada de 31/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `4bc71c81dc1f2341b734ce00c832b4be129e6c21` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 31/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, a prática que faltava neste repo para fechar as onze práticas ESP-01: priorização MoSCoW por prazo fixo com marco de entrega nomeado do próprio produto, requisitos reais classificados em Must Have, Should Have, Could Have e Won't Have this time com justificativa por item, Must Have só no indispensável com teto de sessenta por cento do esforço da janela, Could Have em torno de vinte por cento como contingência, exclusão registrada do que ficou fora, escopo cedendo antes do prazo e reclassificação só com registro. Nenhum cliente, demanda, usuário, métrica ou preço inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto: passada de 01/01/2027

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `4d71fcb35b7bc555fad45d5d18d95ec04254dc47` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 01/01/2027 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, o que faltava neste repo para fechar as treze práticas ESP-01: pontuação RICE de iniciativas reais do produto com Reach, Impact, Confidence e Effort declarados como estimativa de planejamento, fórmula, ordenação resultante e limiar de corte, e OKR com objetivo qualitativo e resultados-chave mensuráveis com linha de base honesta do estado atual verificável e meta. Nenhum cliente, demanda, usuário ou métrica inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.
