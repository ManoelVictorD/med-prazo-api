# Produto — med-prazo-api §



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

## ESP-01 Produto: práticas vigentes (passada de 26/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem amostra, usuário ou métrica afirmada. Medição é local quando existir, sem telemetria de terceiros.

### Feature toggles com ciclo de vida

Fonte: Hodgson e Fowler, Feature Toggles. Todo toggle admitido tem tipo, dono, prazo ou condição de remoção e teste nos dois estados; experimento só liga com hipótese e métrica de guarda registradas antes.

| Toggle | Tipo | Dono | Remoção | Teste nos dois estados |
|---|---|---|---|---|
| MED_DOCS liga OpenAPI e Swagger UI | permissão | mantenedor | sem remoção, desligado por padrão em produção e revisado a cada mudança de rota | ligado em desenvolvimento e desligado em produção, teste nos dois estados |
| contestação detalhada vigente a partir de 01/03/2027 | lançamento | mantenedor | remover o ramo antigo quando a regra nova estiver vigente e provada | data de referência antes e depois da virada testadas |

### Árvore de oportunidade e solução (OST)

North Star (definição registrada, sem telemetria afirmada): contestações do MED preparadas dentro do prazo, com checklist do tipo de golpe e modelo de descrição, a partir de data, valor e tipo informados. Definição registrada sem telemetria coletada hoje; medição local, sem inventar dado.

Oportunidades a partir da dor real:
- vítima contesta tarde e o saldo bloqueável já saiu da conta de destino
- documento errado para o tipo de golpe atrasa a análise
- prazo de cada etapa vive só na cabeça de quem já passou pelo golpe
- regra muda e calculadora velha continua respondendo com a regra antiga

Soluções comparadas:

| Solução | Decisão | Motivo |
|---|---|---|
| API livre com regra, fonte e data em cada resposta | adotada | prazo e checklist saem juntos e auditáveis |
| orientação genérica sem tipo de golpe | descartada | documento certo depende do tipo, e genérico atrasa |
| guardar os dados da vítima para lembrar depois | descartada | nenhum dado pessoal persistido é promessa do produto |
| contestar pelo banco no lugar da vítima | descartada | contestação é ato da vítima na instituição dela |

Hipótese e teste de suposição com limiar antes de construir: checklist por tipo de golpe mais modelo copiável faz a vítima contestar no primeiro dia com documento certo. Teste: caso fictício de golpe do falso advogado com datas dadas; limiar hipotético de montar prazo, checklist e modelo sem ajuda externa. Sem amostra coletada.

### Kano (hipótese, sem amostra)

Classificação hipotética nas classes obrigatória, desempenho, atrativa, indiferente e reversa, sem questionário aplicado e sem coeficiente inventado. Regra de decisão: obrigatória incompleta reprova lançamento; indiferente e reversa só permanecem ou são recusadas com a justificativa registrada.

| Funcionalidade | Classe Kano | Justificativa |
|---|---|---|
| prazo de contestação calculado da data da transação com fonte | obrigatória | é a pergunta central de quem caiu no golpe |
| nenhum dado pessoal persistido | obrigatória | vítima não entrega dado para receber prazo |
| checklist de documentos por tipo de golpe | desempenho | quanto mais certo o documento, menos volta na análise |
| urgência declarada pelos dias restantes | desempenho | ordena a pressa sem esconder a data exata |
| modelo de descrição da contestação copiável | atrativa | tira o bloqueio da página em branco no pior dia |
| webhook de vencimento assinado com HMAC | atrativa | lembra do prazo sem guardar dado da vítima |
| exportar o checklist em PDF | indiferente | copiar resolve; mantida só se custo baixo |
| tema visual da calculadora de demonstração | indiferente | não muda prazo; justificativa registrada |
| pedir senha ou código do banco para contestar | reversa | reproduz o golpe dentro da ajuda; recusada |
| prometer devolução do valor | reversa | devolução depende de saldo bloqueável; recusada |

### CD3: custo de atraso dividido pela duração

Custo de atraso por semana em ordem de grandeza declarada como estimativa de produto, unidade relativa de 1 a 10, sem dado financeiro medido. Duração até resultado utilizável em semanas. Fila ordenada da maior para a menor razão; dependência obrigatória e item de data fixa não são substituídos pela razão.

| Item candidato | Custo de atraso por semana (estimativa) | Duração até utilizável (semanas) | CD3 |
|---|---:|---:|---:|
| guia de contestação por instituição com canal oficial nomeado | 9 | 1 | 9,00 |
| linha do tempo visual das etapas com datas calculadas | 8 | 2 | 4,00 |
| checklist marcável que sobrevive ao fechar a página, só no aparelho | 6 | 2 | 3,00 |
| novos tipos de golpe com checklist conferido na fonte | 6 | 3 | 2,00 |
| exemplo trabalhado por tipo de golpe com datas fictícias | 4 | 2 | 2,00 |

### Pré-mortem

Premissa: daqui a um ano o produto fracassou de forma espetacular e pública. Causas plausíveis específicas, cada uma convertida em mitigação, sinal de alerta precoce ou decisão registrada, com dono:

- Causa: regra do MED muda e a API responde com regra velha. Resposta: mitigação: fonte e data em cada regra e dados versionados editáveis; dono: mantenedor.
- Causa: vítima entende o prazo como garantia de devolução. Resposta: mitigação: limite honesto declarado junto do prazo; dono: mantenedor.
- Causa: webhook sem assinatura válida é aceito por quem integra. Resposta: sinal precoce: rota de validação com tolerância declarada; decisão: exemplo de validação entra no guia; dono: mantenedor.
- Causa: tipo de golpe novo não cabe nos oito tipos atuais. Resposta: sinal precoce: tipo outro com checklist genérico honesto; decisão: tipo novo entra com fonte; dono: mantenedor.
- Causa: valor em ponto flutuante arredonda o Pix contestado. Resposta: mitigação: centavos inteiros em toda a API; dono: mantenedor.

### Mapeamento de suposições

Cada crença classificada em desejabilidade, viabilidade ou factibilidade e posicionada por importância e evidência observável. O quadrante importante e sem evidência é testado primeiro; opinião sem observação conta como ausência de evidência.

| Suposição | Tipo | Importância | Evidência | Teste do quadrante importante sem evidência | Decisão registrada |
|---|---|---|---|---|---|
| vítima quer prazo e documento juntos, não só a data limite | desejabilidade | alta | baixa | caso fictício completo e observação do que é copiado primeiro | perseverar se checklist e modelo forem usados; pivotar a ordem se só o prazo importar |
| oito tipos de golpe cobrem o caso de quem chega | viabilidade | alta | média | classificar casos fictícios variados nos tipos existentes | ampliar tipos onde o outro aparecer demais no teste |
| regra com fonte e data é mantida atual sem esforço grande | factibilidade | média | média | atualizar uma regra guiada e registrar o atrito | pivotar o processo se a atualização travar |
| modelo de descrição reduz o medo de contestar errado | desejabilidade | alta | baixa | preencher o modelo com caso fictício e observar travas | reescrever o modelo onde a pessoa travar |
| webhook assinado é integrável por quem ajuda vítimas | viabilidade | média | baixa | validar assinatura de exemplo seguindo o guia | simplificar o guia se a validação falhar no teste |
| calculadora no navegador basta para quem não usa API | factibilidade | média | média | completar o fluxo só na página de demonstração | perseverar se o fluxo fechar sem sair da página |

### Mapa de impacto

Objetivo mensurável no centro, atores que podem ajudar ou bloquear, impacto como mudança de comportamento observável, entregável ligado a impacto nomeado e suposição testável, sem entrega órfã. Fonte: Gojko Adzic, Impact Mapping. Replanejamento registrado quando o impacto for atingido ou a entrega não mover o comportamento.

Objetivo: contestações do MED preparadas dentro do prazo, com checklist do tipo de golpe e modelo de descrição, a partir de data, valor e tipo informados.

| Ator | Impacto (comportamento observável) | Entregável | Suposição testável |
|---|---|---|---|
| vítima do golpe | contesta dentro do prazo com documento do tipo certo | checklist por tipo e modelo copiável | o caso fictício fecha sem ajuda externa |
| quem ajuda a vítima | usa prazo e urgência para ordenar o atendimento | linha do tempo das etapas | a urgência declarada muda a ordem do atendimento no teste |
| integrador | valida a assinatura do webhook antes de agir | guia de validação HMAC | o exemplo assinado valida e o adulterado reprova |
| mantenedor | atualiza regra só com fonte e data novas | dados versionados editáveis | a atualização guiada é curta e auditável |

## ESP-01 Produto: teste de porta falsa e sensibilidade de preço de Van Westendorp (passada de 29/12/2026)

Registro de produto sem número inventado: hipótese aparece como hipótese, sem exposição feita, sem amostra coletada e sem demanda, clique ou preço afirmado como fato. As duas práticas desta passada completam as nove do catálogo ESP-01 neste repo.

### Teste de porta falsa

Candidata ainda sem demanda provada: lembrete de cada etapa do MED a partir dos prazos calculados, limite de contestação, análise dos bancos recebedores e resposta de procedência, sem guardar dado pessoal da vítima. Ponto de entrada real na calculadora da demonstração, junto ao checklist por tipo de golpe e ao modelo de descrição da contestação, sugerindo disponibilidade sem cobrar por algo inexistente. Fonte: Testing Business Ideas, seção 2.5 Fake Door.

- Hipótese declarada antes da exposição: quem descobriu o prazo de cada etapa quer ser lembrado antes de cada vencimento, porque contestar tarde é o que deixa o saldo fora do alcance da devolução.
- Limiar de decisão definido antes da exposição: construir só se, na janela registrada, os pedidos de aviso superarem os cliques sem pedido e nenhum pedido exigir guardar dado pessoal da vítima; expostos, cliques e pedidos anotados antes de decidir.
- Clique leva a aviso honesto de que ainda não existe, com pedido de aviso opcional, sem cobrança e sem coleta além do pedido.
- Registro do resultado: hipótese, limiar, expostos, cliques e pedidos anotados nesta seção ao fim da janela; sem exposição feita até 29/12/2026, nenhum número é afirmado e a decisão fica pendente da janela.
- Retirada do artefato: a porta sai do ar ao fim da janela do teste, construída ou não a candidata, sem manter promessa no lugar onde a necessidade aparece.

### Sensibilidade de preço de Van Westendorp

Decisão de preço ainda sem faixa provada. Conceito precificado declarado antes da coleta: acesso hospedado à API de prazos do MED, com checklist por tipo de golpe, modelo de contestação e eventos de webhook de vencimento assinados. Unidade de cobrança declarada: reais por mês, por mil consultas. Perfil e tamanho da amostra: fintech, conta digital e serviço de ajuda a vítima de golpe do Pix que hoje explica o MED sem prazo calculado; amostra alvo declarada como estimativa de coleta: 25 respondentes desse perfil, sem amostra coletada até 29/12/2026. Fonte: CRAN, pacote pricesensitivitymeter, Van Westendorp Price Sensitivity Meter Analysis.

Quatro perguntas abertas, nesta ordem, sem valor sugerido na pergunta:
1. Barato demais a ponto de duvidar da qualidade: abaixo de que valor mensal por mil consultas você duvidaria que cada prazo do MED carrega fonte e data conferidas?
2. Barato: a partir de que valor a API pareceria barata diante de uma vítima que contesta tarde, sem documento e fora do prazo?
3. Caro: a partir de que valor ela começaria a parecer cara, mas ainda cogitável para orientar a contestação no primeiro dia?
4. Caro demais para considerar: acima de que valor você nem cogitaria assinar e voltaria a explicar os prazos do MED de memória, caso a caso?

- Respostas fora da ordem crescente entre as quatro perguntas são contadas como inválidas, registradas com a contagem e excluídas das curvas por critério declarado antes da coleta, sem correção silenciosa do valor respondido.
- Leitura: curvas acumuladas das quatro respostas sobre a mesma escala de preço; faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal; ponto de indiferença e ponto ótimo lidos só como referência de percepção, nunca como demanda provada.
- Decisão final cruzada com custo de manter o conceito, margem necessária e teste real de compra antes de qualquer preço virar oferta; percepção de preço sozinha não autoriza cobrar.
- Registro do resultado: conceito, unidade, perfil, tamanho da amostra, respostas inválidas, curvas, os quatro pontos e a decisão tomada anotados nesta seção quando a coleta rodar; sem coleta feita até 29/12/2026, nenhuma faixa é afirmada.

## ESP-01 Produto: análise conjunta, MoSCoW, RICE, OKR e mapeamento de histórias (passada de 02/01/2027)

### Análise conjunta de escolha

Desenho de análise conjunta (conjoint analysis) deste produto, com atributos e níveis para a escolha da fintech que explica o MED à vítima: cálculo entregue (prazos das etapas, prazos e checklist por tipo de golpe, prazos, checklist e modelo de contestação), aviso de vencimento (nenhum, webhook assinado por etapa, webhook assinado com confirmação de leitura), regra aplicada (regra vigente na data do golpe, regra vigente e contestação detalhada de 01/03/2027 quando cabível), preço por mil consultas ao mês (três faixas em reais, da gratuita com limite à hospedada com webhook). Cada tarefa apresenta três pacotes de integração e a opção de seguir explicando o MED sem prazo calculado, que é o estado atual de quem atende vítima. A escolha entre pacotes separa o valor do checklist do valor do webhook, e onde o preço por mil consultas empurra de volta para a explicação manual. Desenho declarado sem amostra coletada. Fonte do método: Green e Srinivasan, Conjoint Analysis in Consumer Research. Nenhum número de preferência é afirmado antes da coleta: atributo, nível e tarefa ficam declarados para a utilidade parcial nascer da escolha, e não de opinião sobre item solto.

### Priorização MoSCoW por prazo fixo

Prazo fixo que manda nesta priorização: contestação detalhada vigente a partir de 01/03/2027, com o ramo antigo removido quando a regra nova estiver vigente e provada. Fonte do método: Clegg e Barker, MoSCoW prioritisation do método DSDM. Com data que não anda, a pergunta deixa de ser o que é bom e passa a ser o que precisa existir quando o prazo chegar.

Must have, sem o que o prazo chega e o produto falha: prazos de cada etapa do MED calculados a partir de data, valor e tipo do golpe, com regra, fonte e data em cada resposta da API.
Should have, importante e esperado, mas o prazo não quebra sem ele: checklist de documentos por tipo de golpe e modelo de descrição da contestação gerados junto do cálculo.
Could have, entra se sobrar fôlego depois do Must e do Should provados: webhook assinado avisando o vencimento de cada etapa para o sistema de quem atende a vítima.
Won't have neste ciclo, fora por decisão registrada e não por esquecimento: protocolo da contestação no banco, dado da vítima persistido e promessa de devolução, porque calcular prazo não é decidir o caso.

### Pontuação RICE

Pontuação RICE das iniciativas reais deste produto, na fórmula Reach vezes Impact vezes Confidence dividido por Effort. Reach é alcance estimado por trimestre, Impact segue a escala de 0,25 a 3, Confidence é percentual de confiança na estimativa e Effort é semanas-pessoa. Todos os números são estimativa de planejamento declarada para ordenar o trabalho, nunca métrica de usuário coletada, porque nenhuma telemetria de uso existe hoje neste produto. Fonte do método: Intercom, RICE scoring model.

| Iniciativa | Reach | Impact | Confidence | Effort | RICE | Leitura |
|---|---|---|---|---|---|---|
| exemplos de integração por linguagem para quem chama a API | 700 | 1 | 90% | 1 | 630 | exemplo pronto encurta a integração de conta digital e serviço de ajuda |
| simulação da contestação detalhada antes de 01/03/2027 | 650 | 2 | 90% | 2 | 585 | quem atende vítima precisa ensaiar a regra nova antes dela valer |
| webhook assinado de vencimento por etapa do MED | 500 | 3 | 80% | 3 | 400 | prazo calculado que ninguém lembra de olhar perde para o calendário da etapa |
| resposta de erro com a etapa e o prazo calculados para depuração | 380 | 1 | 90% | 1 | 342 | erro que mostra a etapa acelera o suporte de quem integrou |
| calendário de feriados bancários por praça no cálculo | 420 | 2 | 60% | 3 | 168 | feriado local empurra prazo e hoje depende de quem chama declarar |

Ordenação resultante: 1º exemplos de integração por linguagem para quem chama a API (630); 2º simulação da contestação detalhada antes de 01/03/2027 (585); 3º webhook assinado de vencimento por etapa do MED (400); 4º resposta de erro com a etapa e o prazo calculados para depuração (342); 5º calendário de feriados bancários por praça no cálculo (168). Limiar de corte deste ciclo: RICE de pelo menos 371; acima dele a iniciativa entra na fila do ciclo, abaixo espera a próxima rodada de pontuação, sem entrar por entusiasmo informal. Recalcular qualquer número pede registro nesta seção com motivo, para a ordenação não mudar em silêncio.

### OKR do ciclo

Objetivo: Vítima de golpe do Pix contestando dentro do prazo de cada etapa do MED, com documento certo para o tipo de golpe e sem promessa de devolução.
Resultados-chave: (1) linha de base hoje, cálculo de prazos com checklist e modelo entregues, sem webhook de vencimento; meta, webhook assinado entregue ou registrado como fora do ciclo com a razão escrita, antes de 01/03/2027. (2) linha de base hoje, nenhuma contagem publicada de casos de prazo conferidos; meta, contagem publicada cobrindo golpe em fim de semana, feriado empurrando etapa e virada da contestação detalhada, 100% com fonte e data. (3) linha de base hoje, zero iniciativas acima do corte RICE entregues; meta, as três primeiras da ordenação entregues com CI verde e nenhum dado de vítima persistido.
Sem telemetria de chamadas hoje, o OKR mede prazo provado e igualdade entre canais, nunca devolução inventada. Fonte do método: Doerr, Measure What Matters, sobre objetivos e resultados-chave.

### Mapeamento de histórias do usuário

Mapa de histórias (story mapping) deste produto, lido da esquerda para a direita na ordem em que a pessoa vive a tarefa. Espinha dorsal, as atividades em sequência: sofrer o golpe e perceber o Pix saindo, abrir a contestação com data, valor e tipo, juntar o documento do tipo de golpe, acompanhar o prazo de cada etapa e saber o que fazer quando uma etapa vencer. Fonte do método: Patton, User Story Mapping.

Esqueleto andante, a primeira fatia horizontal que atravessa a espinha inteira e já entrega valor de ponta a ponta: cálculo dos prazos com checklist do tipo de golpe a partir de data, valor e tipo, porque é o menor pacote que já tira a vítima do escuro.
Fatias seguintes, em ordem de liberação e sempre cortando a espinha inteira em vez de aprofundar um ponto só: a fatia seguinte soma o modelo de descrição e a simulação da regra de 01/03/2027; depois entra o webhook de vencimento, que acompanha etapas já calculadas e não faz sentido antes delas. História nova entra no mapa na atividade certa antes de entrar na fila, para nenhuma funcionalidade nascer fora da jornada de quem usa.
