# Matriz de testes (A65) — med-prazo-api

Todas as camadas possíveis, cada uma com teste/evidência, N/A
justificado por superfície inexistente ou GAP nomeado com dono e
prazo — nunca N/A por improbabilidade. Referência: matriz canônica
do programa (40 camadas) e baseline v2.24.

| # | Camada | Teste / evidência / N/A / GAP |
|---|---|---|
| 1 | Unidade | Suíte pytest (motor, API, CLI, demo, adversarial, webhook) em CI bloqueante |
| 2 | Componente | Motor isolado testado por função (prazos, urgência, checklist, assinatura) sem HTTP |
| 3 | Integração | API + núcleo + dados embarcados via TestClient; CLI sobre o mesmo núcleo |
| 4 | Contrato/API | OpenAPI testado com docs ligados (`/openapi.json` com as rotas) e desligados por padrão em produção (`MED_DOCS`); GET≡POST cobrado por teste |
| 5 | Sistema | Fluxo completo: CLI e API devolvem o mesmo limite 2027-02-28 do cenário falso-advogado |
| 6 | E2E/UI | Demo no Chromium headless (console_check) clicando cenários e calculando |
| 7 | Acessibilidade | HTML semântico, labels ligados aos campos, foco visível, contraste tinta/creme; GAP nomeado: auditoria axe automatizada — dono mantenedor, prazo próximo ciclo |
| 8 | Visual/regressão | Identidade conferida por teste (paleta própria); GAP nomeado: screenshot diff — dono mantenedor, prazo próximo ciclo |
| 9 | Performance | Motor O(1) sem I/O por consulta; demo estática sem recursos externos |
| 10 | Carga | Rate limit por IP testado (429); sem estado compartilhado além do balde de limite |
| 11 | Estresse | Tetos de corpo (413), faixas fechadas de entrada e faixas de valor/data e teto de resumo testados |
| 12 | Soak | Rate limit com teto de baldes e eviction de expirados/LRU testados (`test_rate_limit_teto_de_baldes`); sem estado além disso |
| 13 | Spike | Rate limit absorve pico súbito com 429 e recuperação automática |
| 14 | Segurança SAST | Semgrep + CodeQL security-extended bloqueantes no CI |
| 15 | Segurança DAST | ZAP baseline semanal/no push contra a demo publicada (gate em HIGH) |
| 16 | Segurança IAST | N/A — sem runtime instrumentável aplicável a API sem estado/dados |
| 17 | SCA | pip-audit, Trivy fs+imagem, Socket.dev, Dependabot com cooldown, SBOM CycloneDX no CI |
| 18 | Secret scan | Gitleaks (histórico) + TruffleHog --results=verified,unknown + pre-commit + push protection |
| 19 | Fuzz | Atheris 60 s no CI sobre o motor com entradas adversariais |
| 20 | Pentest | N/A autenticado — sem login/dados (ASVS L1); testes adversariais cobrem a superfície pública |
| 21 | Mutação | GAP nomeado: mutation testing do motor — dono mantenedor, prazo próximo ciclo |
| 22 | Property-based | Invariantes no fuzz (limite após a transação, checklist não vazio); GAP nomeado: Hypothesis dedicado — dono mantenedor, prazo próximo ciclo |
| 23 | Snapshot | Resposta do cenário falso-advogado fixada por teste (limite 2027-02-28, R$ 2.500,00) |
| 24 | Compatibilidade | Python 3.12; demo HTML/CSS/JS sem framework, testada em Chromium |
| 25 | Dispositivo | Layout responsivo com grade fluida; sem sensores nem touch especial |
| 26 | Responsivo | Breakpoints testados por CSS (grade auto-fit, barras empilham no mobile) |
| 27 | Offline/PWA | N/A — demo estática sem PWA nem sincronização; nada para sincronizar |
| 28 | Migração/dados | Dados versionados em JSON; troca de versão é commit revisado, rollback = revert |
| 29 | Contrato de dados | Schema mínimo do JSON validado na carga (slug único, regra com fonte/data); demo≡base cobrado por teste |
| 30 | Backup/restore | Sem banco; restore = redeploy do commit íntegro (INCIDENT-RESPONSE) |
| 31 | Caos/resiliência | Sem dependência externa em runtime; erro genérico 500 sem vazar detalhe |
| 32 | Observabilidade | Uptime horário da demo com issue de alerta; health endpoint; sem PII em log |
| 33 | Aceitação/UAT | Critério da dor: prazo/checklist/modelo por tipo de golpe com fonte — testado |
| 34 | Regressão | Suíte completa a cada push/PR no CI bloqueante |
| 35 | Smoke/sanidade | CLI smoke no CI (tipos + prazos falso-advogado) e uptime pós-deploy |
| 36 | Exploratório | Cenários da demo exercitados no console-check (3 exemplos + manual) |
| 37 | i18n | pt-BR integral; datas ISO sem ambiguidade de fuso; valor em centavos inteiros |
| 38 | Usabilidade | Exemplos de um clique, erro recuperável com mensagem, checklist marcável com progresso |
| 39 | Conformidade LGPD | Sem dado pessoal coletado, gravado ou logado; minimização por construção |
| 40 | Firmware/HIL | N/A — superfície inexistente (sem firmware nem hardware) |

Evidência executável: `python -m pytest -q`,
`python scripts/console_check.py` (console silencioso, A39) e os
workflows bloqueantes em `.github/workflows/` (CI, secret-scan, ZAP,
Scorecard, fuzz, socket, pre-commit, uptime, canary-trava).

## Elevação onda 3 (16/12/2026) — evidência executável (não-visual)

| Camada | Ferramenta real + comando | Resultado medido |
|---|---|---|
| Coverage | pytest-cov 7.1.0, `pytest --cov=src` no CI, `fail_under = 91` (ratchet medido) | 91,7% com branch |
| Mutação | `scripts/mutation_check.py` + `mutation.config.json` (3 mutantes de produção, score_break 100, restauração por hash) no CI | 3/3 mortos, score 100% |
| Performance | p95 do motor em `tests/test_elevacao_onda3.py` (orçamento 500ms) | dentro do orçamento |
| Snapshot | `tests/snapshots/` conferido em `tests/test_elevacao_onda3.py` | verde |
| Frescor de dados | `data/frescor.json` + `scripts/frescor_check.py` no CI e em `atualiza-dados.yml` (semanal); regras MED/Pix (Banco Central) | dentro da validade |

Axe/visual/monolito com mudança de interface: **aguardando** — pausa de design de 16/12/2026; nenhuma mudança visual/interface nesta onda. Os GAPs dessas camadas seguem nomeados acima, sem alegação de fechamento.
Os demais GAPs nomeados acima seguem abertos com dono/prazo (regra 23);
nada aqui declara o repositório impecável.
