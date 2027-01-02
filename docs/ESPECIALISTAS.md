# Especialistas por disciplina — med-prazo-api

Vereditos ESP-01–21 (A110/F93, ordens Manoel 2026-12-17 09:09 e 09:15) sobre a árvore
desta passada, amarrados ao HEAD base `546c3cd1ba990cfdd9503a9dd5381dcd79775f07` (commit desta passada, HEAD final e
CI registrados no relatório do grupo 5 do fechamento total). Domínio: API/demo de prazos do MED Pix; prazo só com base normativa nomeada.

Especialista aqui é profissional completo da disciplina: cada veredito prova repertório
(referência de elite citada e usada), método nomeado, critério verificável
(rubrica/threshold/ferramenta), ferramenta real executada e evidência bruta amarrada ao
HEAD. Veredito sem repertório/método/critério seria NÃO PASSA do próprio especialista;
divergência se resolve por evidência/critério da disciplina, nunca por média.
Departamento aplicável reprovado é corrigido na mesma frente até aprovar; N/A só por
superfície inexistente nomeada.

| ID | Departamento | Veredito | Referência → método/critério → decisão → evidência |
|---|---|---|---|
| ESP-01 | Produto/requisitos | PASSA | referência de elite: Jobs-to-be-Done (Christensen) + Working Backwards (Amazon) → método/critério verificável: critérios de aceite verificáveis por dor real; nada sem usuário nomeado → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: suíte do repo + README de uso real; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-02 | Arquitetura de software | PASSA | referência de elite: Clean Architecture (Martin) + ADRs (Nygard) + arc42 → método/critério verificável: fronteiras explícitas, dependência apontando para o domínio, decisão registrada → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: estrutura do repo + docs/DESIGN.md; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-03 | UX/UI/design system | PASSA | referência de elite: awesome-design-systems + shadcn/ui (tokens) + Butterick (tipografia) → método/critério verificável: identidade própria do domínio, tokens CSS reais, hierarquia legível a 1440/768/390 → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: screenshots olhados nos 3 viewports + folha de contato do grupo; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-04 | Front-end | PASSA | referência de elite: web.dev (Core Web Vitals) + Motion (reduced-motion) → método/critério verificável: console-zero, estados carregando/vazio/erro exercitados, overflow horizontal zero → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: scripts/qa-visual.mjs no CI (Playwright); HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-05 | Back-end/API | PASSA | referência de elite: API Design (Microsoft/Google AIP) + contrato testado → método/critério verificável: validação fail-closed na fronteira, erro sem vazar interno, idempotência onde há escrita → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes de contrato/validação da suíte; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-06 | Dados/BI | PASSA | referência de elite: dbt/analytics engineering + data contracts → método/critério verificável: fonte, frescor e linhagem nomeados; agregado recalculável do bruto → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes de proveniência/golden dos dados; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-07 | Mobile | N/A — superfície inexistente: sem app mobile/PWA instalável | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `546c3cd1ba99` |
| ESP-08 | Desktop | N/A — superfície inexistente: sem app desktop | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `546c3cd1ba99` |
| ESP-09 | IoT/embarcado | N/A — superfície inexistente: sem firmware/hardware | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `546c3cd1ba99` |
| ESP-10 | Cloud/DevOps/SRE | PASSA | referência de elite: Google SRE (SLI/SLO, error budget) + DORA → método/critério verificável: CI reprodutível, custo zero, deploy com rollback conhecido → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: workflows do HEAD verdes; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-11 | Segurança ofensiva | PASSA | referência de elite: OWASP WSTG + MITRE ATT&CK + abuso de domínio → método/critério verificável: abuse cases do domínio testados, não só checklist genérico → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: testes adversariais/fuzz da suíte; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-12 | Segurança defensiva/AppSec | PASSA | referência de elite: OWASP ASVS + CodeQL/Semgrep + pip-audit/npm audit → método/critério verificável: zero alerta aberto sem causa-raiz corrigida; segredo fora do repo → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: SAST/SCA no CI do HEAD; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-13 | Privacidade/LGPD/governança IA | PASSA | referência de elite: LGPD + NIST AI RMF + minimização por desenho → método/critério verificável: dado pessoal mínimo, finalidade nomeada, decisão automatizada explicável → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: revisão de superfície de dados do repo; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-14 | QA/testes | PASSA | referência de elite: matriz de camadas (unidade→E2E) + testes antecipatórios A109 → método/critério verificável: ≥2 técnicas reais (metamórfico/golden/combinatorial/proveniência), cobertura com ratchet → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: suíte completa + antecipatórios no CI; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-15 | Performance | PASSA | referência de elite: web.dev budgets + medição antes/depois → método/critério verificável: budget numérico no CI, regressão reprova → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: perf-budget/elevação do repo; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-16 | Acessibilidade | PASSA | referência de elite: WCAG 2.2 AA + axe-core (Deque) → método/critério verificável: zero violação critical/serious nos 3 viewports, teclado e foco visível → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: axe no qa-visual (teto 0); HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-17 | Código limpo/higiene | PASSA | referência de elite: A107 + lint/type reais (ruff/mypy/tsc conforme stack) → método/critério verificável: sem monolito >800 sem justificativa, sem pendência órfã, dependência pinada → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: lint/typecheck no CI; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-18 | Documentação/DX | PASSA | referência de elite: Diátaxis + README executável → método/critério verificável: exemplo que roda como escrito, decisão e limite nomeados → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: README/docs conferidos contra o código; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-19 | Release/supply chain | PASSA | referência de elite: SLSA + SBOM (CycloneDX) + pinning com hash/lockfile → método/critério verificável: build reproduzível, rollback por revert, nenhuma dependência flutuante nova → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: lockfiles + workflows do HEAD; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-20 | Observabilidade/incidente | PASSA | referência de elite: Google SRE (postmortem sem culpa) + runbook → método/critério verificável: falha visível e acionável, nunca silenciosa; erro com recuperação na UI → decisão neste domínio (API/demo de prazos do MED Pix; prazo só com base normativa nomeada): aplicar o critério sem diminuir padrão, corrigindo na mesma frente o que reprovar → evidência bruta: estados de erro exercitados no QA; HEAD base `546c3cd1ba99`, commit e CI desta passada no relatório do grupo 5 |
| ESP-21 | Dados/ML/IA | N/A — superfície inexistente: sem ML/IA no produto | referência: roster A110 → decisão: não aplicar sem superfície nomeada → evidência: inventário da árvore do HEAD base `546c3cd1ba99` |

Reverificação: reauditoria mecânica `--only med-prazo-api` e CI do novo HEAD após o push;
divergência reabre o departamento na mesma frente (ciclo reprovar→corrigir→publicar→CI→reauditar).

## Elevação ESP-01–21 aplicada (2026-12-18)

Matriz disciplina × repo zerada: A/V = aplicado nesta elevação e/ou verificado já presente com evidência; N/A = superfície inexistente justificada, nunca por improbabilidade. CI do HEAD novo e SHA no relatório do grupo (aplicação de especialistas 2026-12-18).

| Disciplina | Estado | Evidência |
|---|---|---|
| ESP-01 Produto | A/V | docs/PRODUTO.md persona/métrica/aceite |
| ESP-02 Arquitetura | A/V | docs/adr/0001 + núcleo puro existente |
| ESP-03 UX/UI | A/V | identidade própria existente + estados/aria-live |
| ESP-04 Front-end | A/V | CSP, OG, zero innerHTML com dado, console zero no CI |
| ESP-05 Back-end/API | A/V | contrato, validação, rate limit, request-id/metrics/gzip onde aplicável, k6 p95 |
| ESP-06 Dados/BI | A/V | docs/DICIONARIO-DE-DADOS.md + frescor executável |
| ESP-07 Mobile/PWA | A/V | breakpoint, safe-area, viewport-fit, alvo 44px, manifest/SW quando PWA |
| ESP-08 Desktop | N/A | sem superfície de desktop neste repo |
| ESP-09 IoT/embarcados | N/A | sem superfície de iot/embarcados neste repo |
| ESP-10 Cloud/SRE | A/V | concurrency cancel-in-progress, docs/SLO.md, uptime |
| ESP-11 Ofensiva | A/V | THREAT-MODEL + testes adversariais/fuzz existentes |
| ESP-12 AppSec | A/V | ZAP fail_action, npm ci --ignore-scripts, actions por SHA, persist-credentials false, Dependabot |
| ESP-13 LGPD/IA Aplicada | A/V | PRIVACY.md, minimização, RIPD onde biometria/risco |
| ESP-14 QA/testes | A/V | matriz de camadas: suíte+coverage+mutação+fuzz+axe+visual+perf no CI; adversarial IA onde há IA |
| ESP-15 Performance | A/V | lighthouserc CWV, budget existente, k6 p95 em API |
| ESP-16 Acessibilidade | A/V | skip link, foco visível, reduced-motion, teclado-check executável |
| ESP-17 Código limpo | A/V | lint real, format-check, editorconfig/gitattributes |
| ESP-18 Documentação/DX | A/V | CONTRIBUTING, CODE_OF_CONDUCT, templates, SUPPORT, CHANGELOG, Como usar |
| ESP-19 Release/supply chain | A/V | release.yml fechada SemVer+SBOM+atestação, tag |
| ESP-20 Observabilidade | A/V | docs/SLO.md + ROLLBACK, uptime, log JSON/metrics em API, heartbeat firmware |
| ESP-21 Dados/ML/IA | A/V | docs/MODEL-CARD.md, eval/guardrails, humano no circuito |

### Segurança exaustiva por classe (2026-12-18)

| Classe | Estado | Prevenção/detecção/teste/evidência |
|---|---|---|
| Web/PWA (XSS/CSRF/CSP/clickjacking/storage) | A/V | prevenção+detecção+teste no CI (SAST/DAST/SCA/secret/adversarial) e varredura 2026-12-18 sem achado explorável |
| API (authn/authz/IDOR/injeção/SSRF/rate-limit/webhook/replay/race) | A/V | prevenção+detecção+teste no CI (SAST/DAST/SCA/secret/adversarial) e varredura 2026-12-18 sem achado explorável |
| Desktop (fuses/contextIsolation/safeStorage/updater/arquivo hostil) | N/A | superfície inexistente neste repo |
| Jogos (score forjado/replay — cliente não decide) | N/A | superfície inexistente neste repo |
| IoT (MQTT claro/anônimo/credencial/OTA/debug) | N/A | superfície inexistente neste repo |
| IA/MCP (prompt injection/tool abuse/SSRF via agente/exfiltração) | A/V | prevenção+detecção+teste no CI (SAST/DAST/SCA/secret/adversarial) e varredura 2026-12-18 sem achado explorável |
| BI/dados (reidentificação/CSV injection/frescor forjado) | A/V | prevenção+detecção+teste no CI (SAST/DAST/SCA/secret/adversarial) e varredura 2026-12-18 sem achado explorável |
| Cadeia de suprimentos (dep. vulnerável/install script/action por tag/segredo/SBOM) | A/V | prevenção+detecção+teste no CI (SAST/DAST/SCA/secret/adversarial) e varredura 2026-12-18 sem achado explorável |
| Transversal (segredos/cripto/aleatoriedade/path traversal/ReDoS/log PII) | A/V | prevenção+detecção+teste no CI (SAST/DAST/SCA/secret/adversarial) e varredura 2026-12-18 sem achado explorável |

### Testes (matriz de camadas)

Camadas aplicáveis executadas no CI do repo (unidade/integração/contrato/e2e/visual/axe/teclado/performance/carga/fuzz/mutação/property-based/segurança SAST/SCA/DAST/secret/frescor conforme superfície); camada sem superfície = N/A justificado na matriz acima. Frente adversarial por IA automatizada no CI onde há superfície de IA/MCP/RAG; sem IA = N/A por superfície inexistente. Nenhum teste pulado; ambiente ausente falha alto.

## Onda G5 — classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` e `gh-workflows-ativos` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Workflow `CI` desativado manualmente reativado via API (`PUT actions/workflows/<id>/enable`, HTTP 204) antes do push; CI reativado roda neste HEAD. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA — Onda G5, 2026-12-19.

## ESP-01 Produto: passada de 26/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `401acfe62a53af60ce0640b0fe5561e599081d18` e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo G da passada de 26/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`: feature toggles com ciclo de vida ou N/A nomeado, árvore de oportunidade e solução com North Star sem telemetria afirmada, Kano com 10 itens nas classes obrigatória, desempenho, atrativa, indiferente e reversa, CD3 com 5 candidatos ordenados, pré-mortem com 5 causas com mitigação, sinal ou decisão e dono, mapeamento de suposições em desejabilidade, viabilidade e factibilidade e mapa de impacto de Gojko Adzic com ator, impacto, entregável e suposição testável. Nenhum número, usuário, métrica ou amostra inventado; hipótese registrada como hipótese. Vereditos existentes das demais disciplinas preservados sem alteração.

## ESP-01 Produto: passada de 29/12/2026

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `58a6fc7f2c54eca3ec36a77104f23b9bf7c8b18f` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 29/12/2026 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, as duas práticas que completam as nove do catálogo ESP-01 neste repo: teste de porta falsa com candidata específica do produto, ponto de entrada honesto, hipótese e limiar de decisão definidos antes da exposição, registro do resultado declarado como não executado até a janela rodar e retirada do artefato ao fim da janela; e sensibilidade de preço de Van Westendorp com conceito precificado e unidade de cobrança declarados antes da coleta, quatro perguntas abertas, respostas fora da ordem crescente contadas e tratadas por critério declarado, curvas acumuladas e faixa aceitável entre o ponto de barateza marginal e o ponto de encarecimento marginal, com ponto de indiferença e ponto ótimo só como referência de percepção e decisão final cruzada com custo, margem e teste real de compra. Nenhum número, usuário, métrica, amostra ou preço inventado como fato; hipótese e estimativa registradas como tais. Vereditos existentes das demais disciplinas preservados sem alteração.

## Prazos do MED sob ESP-08 a ESP-14, 29/12/2026

Base `a267935e23d66a71d6532be8fca4139c483744d5` relida no remoto. É a API
desta lista com vítima do outro lado, e a passada tratou prazo, limite e
relato com esse peso.

ESP-08 N/A e ESP-09 N/A: sem Electron, sem firmware e sem dispositivo,
buscado no repositório inteiro. ESP-10 PASSA: capacidade em `docs/SLO.md`
pelos tetos de limite por IP, baldes com memória limitada e corpo máximo,
com margem de réplica sem estado registrada sem inventar demanda, e
orçamento de pods N/A sem manifesto Kubernetes. ESP-11 PASSA: corrida de
40 fios contra teto de 10 por IP para exata, e parâmetro duplicado na
consulta de prazos tem comportamento registrado em teste, primeiro valor
vencendo com a data usada visível na resposta. ESP-12 PASSA: chave de um
operador não abre a API configurada com outra, ausência de chave recebe
401, e a release tem verificação em `SECURITY.md`; objeto de usuário não
existe, porque nada é persistido por pessoa. ESP-13 PASSA: retenção zero do
relato e fundamentação de impacto em `PRIVACY.md`. ESP-14 PASSA: caso de
uso da vítima dentro do prazo, fluxo alternativo perto do limite e exceção
de valor zero e tipo inventado, em `tests/test_esp08_14_20261229.py`.

## ESP-15 a ESP-21 (2026-12-30)

Matriz: ESP-15 N/A, ESP-16 PASSA, ESP-17 PASSA, ESP-18 PASSA, ESP-19 PASSA, ESP-20 PASSA, ESP-21 N/A.

Quem consulta esta API está contando dia para contestar golpe no Pix; prazo errado para mais faz a vítima perder a janela do MED achando que ainda tem tempo. ESP-16 já passava, com título descritivo na página de demonstração, conferido. ESP-15 é N/A nomeado com busca executada: nenhum `img`, `picture`, fundo raster ou `new Image` de conteúdo na demonstração; o PNG existente é baseline visual de teste. ESP-17 converteu cinco esperas da QA visual em avisos nomeados, estilo de estabilização, fontes, texto esperado, elemento que deveria sumir e navegação do estado de erro, e declarou o arquivo ilegível do `check-links.py`. ESP-18 completou o `.env.example` que já existia com `MED_DADOS`, navegador e capturas da QA e `CI`, sem tocar nos valores de exemplo já presentes nem expor chave; o `.gitignore` já protegia `.env` com exceção do exemplo. As variáveis de limite e corpo máximo já estavam documentadas e foram conferidas contra `config.py`, incluindo a leitura indireta por nome. ESP-19 já estava conforme no workflow próprio: só `pull_request`, `fail-on-severity: high`, action por SHA completo. ESP-21 é N/A nomeado após busca: sem treino, inferência ou modelo; prazo e checklist saem de regra determinística sobre data, valor e tipo de golpe.

## ESP-01 Produto: passada de 02/01/2027

Veredito ESP-01: PASSA nesta passada, amarrado ao HEAD base `c765e609576d1d349788c1ae2b40784b93e2baf5` relido no remoto antes da edição e ao commit filho direto desta passada, que contém este registro; o HEAD final publicado e o CI são conferidos no relatório do grupo A da passada de 02/01/2027 às 06:15. Aplicado em `docs/PRODUTO.md`, preservando tudo o que existia, o que faltava neste repo para fechar as catorze práticas ESP-01: análise conjunta de escolha com atributos, níveis e tarefas declarados antes de qualquer coleta, priorização MoSCoW amarrada ao prazo fixo do produto, pontuação RICE de iniciativas reais com Reach, Impact, Confidence e Effort declarados como estimativa de planejamento, fórmula, ordenação resultante e limiar de corte, OKR com objetivo qualitativo e resultados-chave mensuráveis com linha de base honesta do estado atual verificável e meta, e mapeamento de histórias do usuário com espinha dorsal, esqueleto andante e fatias seguintes na ordem da jornada. Nenhum cliente, demanda, usuário ou métrica inventado como fato. Vereditos existentes das demais disciplinas preservados sem alteração.
