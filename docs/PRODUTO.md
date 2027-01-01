# Produto — IPVA 2027 em dados



## Persona
Quem sente a dor que este projeto resolve, no contexto de uso real
descrito no README. Sem persona inventada além do uso documentado.

## Métrica de sucesso
A tarefa principal conclui sem erro e sem vazamento: suíte verde,
console limpo, demonstração abrindo e fluxo principal executável de
ponta a ponta por um usuário novo seguindo o "Como usar".

## Critérios de aceite
- Fluxo principal funciona como documentado, com estados de erro claros.
- Nenhum dado sai do dispositivo/serviço sem necessidade declarada
  (ver PRIVACY.md quando aplicável).
- Acessível por teclado, com foco visível e movimento reduzido.
- Regressão coberta por teste automatizado no CI.

## ESP-01 Produto: feature toggles com ciclo de vida (2026-12-25)

Nenhum toggle de experimento ativo hoje, sem hipótese de experimento ligada e sem métrica de guarda coletada. Todo toggle novo nasce registrado com tipo (release, experimento, operação com kill switch ou permissão), dono, prazo de remoção e teste nos dois estados antes de ligar. Experimento só liga com hipótese e métrica de guarda escritas antes. Fonte: Hodgson e Fowler, Feature Toggles, martinfowler.com.

Toggle candidato nomeado: exibição de UF recém confirmada, tipo release, dono mantenedor, remoção após a UF entrar na vitrine com fonte conferida, teste nos dois estados (UF visível e UF ainda na lista a verificar). Kill switch de operação: retirar a UF da vitrine na mesma passada se o ato for retificado.

## ESP-01 Produto: árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): consultas de calendário confirmado por UF com custo efetivo anualizado entendido, definição registrada sem telemetria coletada hoje e medição apenas local quando houver.

Oportunidades a partir da dor real:
- calendários copiados misturam ato oficial, projeção do ano anterior e chute sem dizer qual é qual
- desconto percentual sozinho não compara à vista contra parcelado entre estados
- UF sem ato oficial localizado some da tabela ou ganha data projetada sem aviso
- fonte e data de conferência ficam longe do número que decide o pagamento

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| base versionada só com UF confirmada em ato oficial, UF sem ato fora da vitrine e custo efetivo anualizado | adotada | separa confirmado de projeção e torna a decisão comparável |
| tabela única com as 27 UFs projetando o padrão do ano anterior | descartada | publicaria data estimada como se fosse calendário |
| raspagem automática dos sites das secretarias estaduais | descartada por enquanto | sem fonte estável por UF, prometeria frescor que não confirma |
| calculadora genérica de desconto percentual | descartada | esconde a taxa implícita de parcelar |

Hipótese: mostrar custo efetivo anualizado ao lado do desconto faz o motorista comparar estados sem converter de cabeça. Teste de suposição: pessoa compara duas UFs confirmadas e explica qual parcelamento custa mais; limiar hipotético de acertar a ordem sem ajuda. Sem amostra coletada.

## ESP-01 Produto: Kano (hipótese, sem amostra)

Classificação hipotética de produto, sem questionário aplicado, sem par funcional e disfuncional coletado e sem coeficiente inventado. Regra de decisão: funcionalidade da classe obrigatória incompleta reprova o lançamento; item das classes indiferente e reversa só permanece ou é recusado com a justificativa registrada na tabela. Fonte: Kano, Seraku, Takahashi e Tsuji, Attractive Quality and Must-Be Quality, 1984.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| UF sem ato oficial fora da vitrine, nunca com data projetada | obrigatória | projeção não pode virar calendário |
| fonte oficial e data de conferência por UF | obrigatória | número sem proveniência não decide pagamento |
| custo efetivo anualizado do parcelamento por UF | desempenho | comparação mais completa gera decisão melhor |
| calendário por final de placa nas UFs confirmadas | desempenho | quanto mais UF confirmada, maior o alcance útil |
| comparação entre estados na mesma tela | atrativa | responde onde parcelar custa menos sem planilha |
| reprodução da base com um comando | atrativa | quem audita refaz a coleta sem depender do autor |
| exportação da tabela em CSV | indiferente | útil para guardar, não decide uso; mantida por custo baixo |
| gráfico de alíquota por UF | indiferente | enfeita a leitura sem mudar a decisão; justificado como apoio |
| data estimada para UF sem ato oficial | reversa | criaria vencimento falso; recusada |
| ranking de estado mais barato sem custo efetivo | reversa | compararia desconto bruto e induziria erro; recusado |

## ESP-01 Produto: CD3 (custo de atraso dividido pela duração)

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto (unidade relativa de 1 a 10), sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão, com recálculo quando escopo ou prazo mudar. Fonte: Donald G. Reinertsen, The Principles of Product Development Flow, 2009.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| revisão da base a cada novo ato oficial publicado | 10 | 1 | 10,00 |
| aviso de frescor vencido quando a conferência envelhecer | 9 | 1 | 9,00 |
| página por UF com fonte, ato e calendário juntos | 8 | 2 | 4,00 |
| comparativo de custo efetivo entre UFs confirmadas | 6 | 2 | 3,00 |
| histórico de mudanças da base entre coletas | 5 | 2 | 2,50 |

## ESP-01 Produto: pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, escritas antes da discussão, agrupadas e convertidas em mitigação, sinal de alerta precoce ou decisão registrada com dono. Fonte: Gary Klein, Performing a Project Premortem, Harvard Business Review, setembro de 2007.

- Causa: motorista paga na data de UF que ainda não publicou ato, achando que a ausência era confirmação. Resposta: mitigação: UF fora da vitrine nomeada como sem calendário oficial localizado; dono: mantenedor.
- Causa: secretaria retifica o calendário e a base fica velha em janeiro. Resposta: sinal precoce: data de conferência visível por UF; decisão: revisar a base a cada ato novo; dono: mantenedor.
- Causa: custo efetivo é lido como juros cobrados pelo estado. Resposta: mitigação: rótulo de taxa implícita de abrir mão do desconto junto ao valor; dono: mantenedor.
- Causa: captura de tela circula sem fonte e vira verdade em grupo de mensagens. Resposta: mitigação: fonte e data junto aos valores, não só no rodapé; dono: mantenedor.
- Causa: alíquota de passeio é aplicada a moto ou caminhão pelo leitor. Resposta: mitigação: categoria declarada no cabeçalho da tabela; dono: mantenedor.

## ESP-01 Produto: mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e por evidência observável. Opinião sem observação conta como ausência de evidência. O quadrante importante e sem evidência é testado primeiro, e a decisão de perseverar, pivotar ou encerrar fica registrada com o resultado do teste quando ele rodar. Fonte: David J. Bland e Alexander Osterwalder, Testing Business Ideas, Strategyzer.

| Suposição | Tipo | Importância | Evidência observável | Teste | Decisão registrada |
|---|---|---|---|---|---|
| motorista quer comparar estados antes de decidir à vista ou parcelado | desejabilidade | alta | sem evidência observável | teste do quadrante importante sem evidência: comparar duas UFs e explicar a ordem do custo | perseverar se explicar sem ajuda; pivotar o rótulo se confundir |
| atos oficiais das UFs restantes serão localizáveis antes do vencimento | factibilidade | alta | parcial, 9 UFs confirmadas na foto de 13/12/2026 | revisar a lista a verificar a cada semana de dezembro | perseverar mantendo UF sem ato fora da vitrine |
| base gratuita e reproduzível sustenta manutenção sem receita | viabilidade | média | sem evidência observável | medir esforço de cada atualização de base | perseverar enquanto a atualização couber em uma passada |
| custo efetivo anualizado é entendido sem formação financeira | desejabilidade | alta | sem evidência observável | teste de explicação com caso real de duas UFs | pivotar para exemplo em reais se a taxa confundir |

## ESP-01 Produto: mapa de impacto

Objetivo mensurável: nenhuma UF exibida sem ato oficial e toda comparação à vista contra parcelado com custo efetivo e fonte visíveis, conferido na base versionada a cada coleta. Sem entrega órfã de objetivo, ator e impacto. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento. Fonte: Gojko Adzic, Impact Mapping, gojko.net.

| Ator | Impacto (mudança de comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| motorista | decide à vista ou parcelado pelo custo efetivo, não pelo desconto bruto | tabela por UF com custo efetivo anualizado | suposição testável: ele ordena dois parcelamentos pelo custo sem ajuda |
| mantenedor | atualiza a base só com ato oficial localizado | lista a verificar separada da vitrine | suposição testável: nenhuma data projetada entra na vitrine |
| quem audita | reproduz a coleta e confere fonte e data por UF | comando de reprodução e fonte por linha | suposição testável: a reprodução gera a mesma base |
| secretaria estadual | publica ato que entra na base na coleta seguinte | revisão da base a cada ato novo | suposição testável: ato novo aparece com data de conferência atualizada |

## ESP-01 Produto: teste de porta falsa e sensibilidade de preço de Van Westendorp (passada de 28/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem exposição feita, sem amostra coletada e sem demanda, clique ou preço afirmado como fato. As duas práticas desta passada completam as nove do catálogo ESP-01 neste repo.

### Teste de porta falsa

Candidata ainda sem demanda provada: alerta por UF quando o calendário oficial de 2027 sair do estado a verificar para confirmado, com aviso antes do vencimento do desconto. Ponto de entrada real na página da comparação entre estados, junto às 18 UFs fora da vitrine em a_verificar, onde a ausência do calendário aparece, sugerindo disponibilidade sem cobrar por algo inexistente. Fonte: Testing Business Ideas, seção 2.5 Fake Door.

- Hipótese declarada antes da exposição: quem compara estados quer ser avisado quando a sua UF ganhar ato oficial, em vez de voltar à página em janeiro.
- Limiar de decisão definido antes da exposição: construir só se, na janela registrada, os pedidos de aviso forem a maioria dos cliques na porta e houver pedidos de pelo menos 3 UFs distintas entre as 18 a verificar; expostos, cliques e pedidos anotados antes de decidir.
- Clique leva a aviso honesto de que ainda não existe, com pedido de aviso opcional, sem cobrança e sem coleta além do pedido.
- Registro do resultado: hipótese, limiar, expostos, cliques e pedidos anotados nesta seção ao fim da janela; sem exposição feita até 28/12/2026, nenhum número é afirmado e a decisão fica pendente da janela.
- Retirada do artefato: a porta sai do ar ao fim da janela do teste, construída ou não a candidata, sem manter promessa no lugar onde a necessidade aparece.

### Sensibilidade de preço de Van Westendorp

Decisão de preço ainda sem faixa provada. Conceito precificado declarado antes da coleta: assinatura de dados do IPVA com calendário confirmado por UF, fonte e data de conferência, entregue em arquivo e aviso de mudança de ato oficial. Unidade de cobrança declarada: reais por ano, por UF acompanhada. Perfil e tamanho da amostra: despachante, frotista pequeno e contador que confere vencimento de vários veículos; amostra alvo declarada como estimativa de coleta: 30 respondentes desse perfil, recrutados fora da base atual, sem amostra coletada até 28/12/2026. Fonte: CRAN, pacote pricesensitivitymeter, Van Westendorp Price Sensitivity Meter Analysis.

Quatro perguntas abertas, nesta ordem, sem valor sugerido na pergunta:
1. Barato demais a ponto de duvidar da qualidade: abaixo de que valor anual por UF você duvidaria que o calendário veio mesmo de ato oficial conferido?
2. Barato: a partir de que valor anual por UF a assinatura pareceria barata para o trabalho de conferência que ela evita?
3. Caro: a partir de que valor anual por UF ela começaria a parecer cara, mas ainda cogitável para a sua frota ou carteira?
4. Caro demais para considerar: acima de que valor anual por UF você nem cogitaria assinar e voltaria a conferir estado por estado na mão?

- Respostas fora da ordem crescente entre as quatro perguntas são contadas como inválidas, registradas com a contagem e excluídas das curvas por critério declarado antes da coleta, sem correção silenciosa do valor respondido.
- Leitura: curvas acumuladas das quatro respostas sobre a mesma escala de preço; faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal; ponto de indiferença e ponto ótimo lidos só como referência de percepção, nunca como demanda provada.
- Decisão final cruzada com custo de manter o conceito, margem necessária e teste real de compra antes de qualquer preço virar oferta; percepção de preço sozinha não autoriza cobrar.
- Registro do resultado: conceito, unidade, perfil, tamanho da amostra, respostas inválidas, curvas, os quatro pontos e a decisão tomada anotados nesta seção quando a coleta rodar; sem coleta feita até 28/12/2026, nenhuma faixa é afirmada.

## ESP-01 Produto: análise conjunta de escolha (passada de 30/12/2026)

Decisão que a análise precisa sustentar: montar a assinatura de dados do IPVA que despachante, frotista pequeno e contador escolheriam para acompanhar vencimento de vários veículos sem tabela copiada. Registro sem número inventado: atributo e nível abaixo são do produto real já descrito neste documento, hipótese aparece como hipótese e nenhum respondente, escolha, demanda ou preço é afirmado como fato. Fonte: Stanford Graduate School of Business, Conjoint Analysis in Marketing Research: A Review of New Developments, Working Paper 1070.

Atributos poucos e independentes, com níveis realistas e concretos:
- cobertura de estados: só as UFs confirmadas em ato oficial; confirmadas mais lista a verificar sinalizada; todas as UFs com estado de confirmação por UF.
- aviso de mudança: sem aviso; aviso quando ato oficial novo sair ou for retificado; aviso mais republicação da conta com a diferença mostrada.
- entrega dos dados: consulta na página; arquivo baixável reproduzível com um comando; arquivo mais comparação entre estados com custo efetivo anualizado.
- preço: três níveis em reais por ano por UF acompanhada, fixados antes da coleta a partir da faixa de percepção quando ela existir, sem valor afirmado nesta seção.

Combinações impossíveis ou proibidas declaradas antes da coleta: perfil com UF sem ato oficial apresentada como confirmada é proibido, assim como aviso de mudança sem fonte e data do ato novo; nenhum nível promete data estimada. Perfil combinado fora dessas proibições é montado só com os níveis acima, sem nível novo criado na hora da tarefa.

Tarefa de escolha repetida: em cada tarefa, escolher entre três perfis completos de assinatura ou nenhum deles, imaginando acompanhar a própria frota ou carteira no vencimento de janeiro. A opção de nenhum fica sempre visível, porque recusar todos os perfis é resposta real e não erro de coleta. A ordem dos perfis e das tarefas varia entre respondentes para a posição não virar atributo escondido.

- Hipótese declarada antes da coleta: quem confere vários veículos troca cobertura ampla por fonte oficial datada e aviso de retificação, e aceita pagar por UF só quando o aviso vem junto da republicação da conta.
- Perfil e tamanho da amostra: despachante, frotista pequeno e contador que confere vencimento de vários veículos; amostra alvo declarada como estimativa de coleta: 30 respondentes desse perfil, sem coleta até 30/12/2026.
- Leitura só após a coleta: utilidades parciais estimadas por nível e importância relativa de cada atributo lida pela amplitude entre seus níveis, com a contagem de escolhas de nenhum relatada junto, sem transformar preferência declarada em demanda provada.
- Simulação de preferência só dentro dos níveis testados, nunca extrapolada para nível, preço ou combinação fora da tarefa, e nunca lida como receita ou venda provada.
- Decisão final cruzada com o custo de entregar cada nível escolhido e com teste real de compra ou uso antes de qualquer perfil virar oferta, plano ou preço público.
- Registro do resultado: NÃO executado e sem coleta até 30/12/2026. Quando rodar, atributos, níveis, proibições, tarefas, perfil, tamanho da amostra, utilidades parciais, importâncias relativas, simulações dentro dos níveis testados e decisão tomada serão anotados nesta seção; até lá nenhuma utilidade, importância ou preferência é afirmada.

## ESP-01 Produto: priorização MoSCoW por prazo fixo (passada de 31/12/2026)

Prazo que manda nesta classificação: a janela de entrega declarada desta base fecha na abertura dos vencimentos de janeiro de 2027 das UFs já confirmadas em ato oficial, marco que o próprio calendário impõe e que não se move porque a tabela atrasou. A data é o marco declarado do produto, não promessa a cliente nomeado, e nenhum requisito abaixo inventa usuário, demanda, métrica ou preço. Fonte: Agile Business Consortium, What is MoSCoW Prioritization.

Must Have, só o que sem ele a entrega perde o sentido ou fica ilegal, insegura ou inviável, somando no máximo sessenta por cento do esforço da janela:
- UF confirmada só entra na vitrine com ato oficial citado e data de conferência ao lado do vencimento, porque sem proveniência a base vira mais uma tabela copiada e perde o sentido.
- UF sem ato localizado fica fora da vitrine, sinalizada como a verificar, nunca com data projetada, porque publicar estimativa como calendário induz pagamento errado e torna a entrega insegura.
- custo efetivo anualizado do parcelamento calculado e conferido por UF publicada, porque comparar desconto percentual sozinho esconde a taxa implícita de parcelar.

Should Have, importante e esperado, mas a entrega ainda se sustenta sem ele se a janela apertar:
- calendário por final de placa nas UFs confirmadas, porque ajuda quem confere vários veículos, mas a vitrine por UF já sustenta a decisão de janeiro.
- arquivo baixável reproduzível com um comando, porque facilita despachante e contador, sem bloquear quem consulta na página.

Could Have, desejável e primeiro a sair, reservado em torno de vinte por cento do esforço como contingência da janela:
- comparação de custo efetivo entre estados lado a lado, porque útil para frota que roda em mais de uma UF, entra só se sobrar fôlego.
- aviso de retificação de ato já publicado, porque valioso quando o estado corrige o calendário, dispensável se nenhum ato mudar.

Won't Have this time, fora desta entrega com exclusão registrada para não voltar de forma informal:
- raspagem automática dos sites das secretarias estaduais: exclusão registrada: sem fonte estável por UF, prometeria frescor que não confirma.
- tabela com as 27 UFs projetando o padrão do ano anterior: exclusão registrada: projeção não pode vestir roupa de calendário oficial.

Se a janela apertar, corta-se comparação entre estados e aviso antes de tocar em proveniência: escopo cede, o vencimento de janeiro não. Reclassificar qualquer item pede registro nesta seção com motivo e data, nunca acerto informal em conversa.

## ESP-01 Produto: pontuação RICE e OKR (passada de 01/01/2027)

Pontuação RICE das iniciativas reais deste produto, na fórmula Reach vezes Impact vezes Confidence dividido por Effort. Reach é alcance estimado por trimestre, Impact segue a escala de 0,25 a 3, Confidence é percentual de confiança na estimativa e Effort é semanas-pessoa. Todos os números são estimativa de planejamento declarada para ordenar o trabalho, nunca métrica de usuário coletada, porque nenhuma telemetria de uso existe hoje neste produto. Fonte do método: Intercom, RICE scoring model.

| Iniciativa | Reach | Impact | Confidence | Effort | RICE | Leitura |
|---|---|---|---|---|---|---|
| calendário por final de placa nas UFs confirmadas | 900 | 2 | 80% | 2 | 720 | quem confere frota pequena ganha a data exata sem abrir ato por ato |
| arquivo baixável reproduzível com um comando | 500 | 1 | 90% | 1 | 450 | contador e despachante levam a base para a própria planilha |
| aviso de retificação de ato já publicado | 350 | 3 | 60% | 3 | 210 | retificação silenciosa é o erro mais caro para quem já se programou |
| comparação de custo efetivo entre estados lado a lado | 300 | 1 | 70% | 2 | 105 | interessa a quem roda em mais de uma UF, público menor nesta base |
| histórico de conferência por UF com atos anteriores | 200 | 0,5 | 80% | 2 | 40 | auditoria do passado ajuda, mas não muda o pagamento de janeiro |

Ordenação resultante: 1º calendário por final de placa nas UFs confirmadas (720); 2º arquivo baixável reproduzível com um comando (450); 3º aviso de retificação de ato já publicado (210); 4º comparação de custo efetivo entre estados lado a lado (105); 5º histórico de conferência por UF com atos anteriores (40). Limiar de corte deste ciclo: RICE de pelo menos 158; acima dele a iniciativa entra na fila do ciclo, abaixo espera a próxima rodada de pontuação, sem entrar por entusiasmo informal. Recalcular qualquer número pede registro nesta seção com motivo, para a ordenação não mudar em silêncio.

OKR do ciclo. Objetivo: Ser a base de IPVA 2027 que ninguém precisa conferir duas vezes: cada vencimento publicado rastreável até o ato oficial que o sustenta.
Resultados-chave: (1) linha de base hoje, sem contagem publicada de cobertura por UF; meta, contagem publicada e 100% das UFs na vitrine com ato oficial citado e data de conferência ao lado do vencimento. (2) linha de base hoje, zero iniciativas acima do corte RICE entregues; meta, as duas primeiras da ordenação entregues com testes e CI verde no HEAD publicado. (3) linha de base hoje, nenhuma retificação tratada em registro próprio; meta, toda retificação de ato localizado registrada na base na mesma passada em que for conhecida, com a UF retirada ou corrigida na vitrine.
Objetivo sem número de usuário porque nenhuma telemetria é coletada hoje: o que se mede é a base, a proveniência e a entrega, que são verificáveis no repositório.
