# Threat Model — med-prazo-api

## Ativos
- A integridade dos prazos (80/7/11 dias não podem virar outro número por
  truque de entrada; regra sem fonte nunca passa por oficial).
- A disponibilidade da API (consulta abusiva não derruba o serviço).
- A máquina de quem hospeda (entrada de terceiros não lê arquivo nem rede).
- A confiança de quem foi golpeado (prazo errado faz perder a devolução).
- O segredo do webhook (assinatura forjada dispararia alerta falso).

## Ameaças e controles
| Ameaça | Probabilidade/impacto | Controle | Teste/evidência |
|---|---|---|---|
| Entrada hostil (tipo gigante, NUL, path traversal, emoji) | alta / baixo | Validação de domínio no núcleo; erro sem eco da entrada | `test_tipo_hostil_recusado`, `test_erro_nao_ecoa_entrada` |
| Valor absurdo ou em ponto flutuante (dinheiro errado no modelo) | média / médio | Centavos inteiros em faixa fechada; bool/float recusados | `test_entrada_invalida_recusada`, `test_post_com_tipos_errados_422` |
| Data fora de domínio ou referência anterior à transação | média / médio | Intervalo fechado 2020-11-16–2100-01-01 e ordem cobrada | `test_referencia_anterior_a_transacao` |
| Resumo de fatos com link ou caractere de controle (isca no modelo) | média / médio | Teto de 1000 caracteres, links recusados, controles removidos | `test_resumo_com_link_ou_longo_recusado` |
| Corpo gigante / chunked (DoS) | alta / médio | Teto de bytes em fluxo antes do parsing; 413 | `test_corpo_grande_413` |
| Abuso de consultas (flood) | alta / médio | Rate limit por IP (429) | `test_rate_limit_429` |
| Assinatura de webhook forjada ou replay | média / alto | HMAC-SHA256, tolerância de 5 min, `compare_digest`, segredo só por ambiente | `test_assinatura_replay_e_adulteracao`, `test_webhook_gerar_e_validar` |
| SSRF via webhook (URL de terceiro) | baixa / alto | A API não chama URL nenhuma: devolve evento assinado para o integrador disparar | revisão de código; `core/webhook.py` sem cliente HTTP |
| Orientação lida como garantia oficial/devolução certa | alta / alto | Fonte, data, natureza e aviso em toda resposta; limite honesto no README e na demo | `test_regras_com_fonte_e_data` |
| Regra do MED desatualizada (norma muda) | alta / médio | Dados versionados e editáveis sem código; versão na resposta | `data/regras-med.json`, `test_demo_data_espelha_tipos` |
| XSS na demo via entrada | média / médio | Saída só com `textContent`, CSP `default-src 'self'`, sem recursos externos, frame-buster, console silencioso (A39) | `test_demo_espelha_o_motor`, console-check em CI |
| Chave de API ausente em produção | baixa / alto | Fail-closed: `MED_ENV=prod` sem `MED_API_KEY` não sobe; comparação em tempo constante | `test_prod_sem_chave_nao_sobe`, `test_chave_exigida_quando_configurada` |
| Supply chain (dependência/Action comprometida) | baixa / alto | Deps fixadas, pip-audit/Trivy/Socket, Actions por SHA + `actions.lock`, Gitleaks/TruffleHog, Dependabot com cooldown | CI bloqueante |
| Segredo vazado no repo | baixa / alto | Gitleaks + TruffleHog `--results=verified,unknown`, pre-commit, push protection | workflows `ci.yml`/`secret-scan.yml` |
| Config de agente/IDE plantada (A70) | baixa / alto | CODEOWNERS em workflows e caminhos de config; nenhum hook versionado | `.github/CODEOWNERS` |
| Vazamento de dado pessoal da vítima | baixa / alto | Sem cadastro, sem persistência, sem log do pedido; modelo com marcadores; demo 100% no navegador | revisão de código; `test_post_com_tipos_errados_422` |

Superfícies inexistentes (N/A justificado): sem banco de dados, sem
upload de arquivo, sem autenticação de usuário final, sem pagamento, sem
IA/LLM e sem chamada a serviço externo — logo sem SQLi e sem prompt
injection nesta versão. O webhook é evento assinado devolvido ao
integrador, não chamada de saída.

## Cobertura por catálogo (A57–A64)
- **A57 catálogo de ameaças:** superfície mapeada acima (API pública sem
  login, demo estática, webhook assinado, CI/supply chain); cobertura
  declarada por superfície, nunca absoluta. Probabilidade baixa não
  exclui ameaça: cada linha tem prevenção, detecção (CI/alertas) e teste
  ou N/A por superfície inexistente.
- **A58 ASVS:** nível L1 aplicável (sem login/dados pessoais); achados
  mapeiam OWASP API Top 10 (validação de entrada, rate limiting, erro
  genérico, assinatura de webhook).
- **A59 LLM/agente:** N/A — não há IA, LLM, MCP nem agente no produto.
- **A60 KEV∩inventário:** SBOM CycloneDX gerado no CI a cada push;
  dependências fixadas e auditadas (pip-audit/Trivy/Dependabot).
- **A61 SLSA:** sem release pública de artefato nesta versão (N/A
  registrado); imagem Docker construída e escaneada no CI.
- **A62 superfícies cloud/K8s/IoT/mobile/desktop:** N/A — só API HTTP +
  site estático; container roda sem privilégio, read-only,
  `cap_drop: ALL`.
- **A63 humano:** mantenedor único; CODEOWNERS nos workflows; PVR ligado;
  mudança sensível passa por revisão do dono.
- **A64 resposta exercitada:** plano em
  [docs/INCIDENT-RESPONSE.md](docs/INCIDENT-RESPONSE.md); uptime horário
  com issue de alerta; matriz de testes em
  [docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md) (A65).

## Fora de escopo
- Contestar pelo usuário ou falar com o banco: a contestação é da vítima,
  na instituição dela.
- Garantia de devolução: depende de saldo bloqueável nas contas rastreadas.
- Persistência de consultas ou de eventos de webhook: a resposta é o resultado.

## Resposta a incidente
Ver [docs/INCIDENT-RESPONSE.md](docs/INCIDENT-RESPONSE.md). Resumo:
revogar `MED_API_KEY`/`MED_WEBHOOK_SECRET`, publicar correção com
changelog e avisar pelo SECURITY.md (PVR/e-mail).

## Canary token (A49)

- **Canary token (A49) plantado em 16/12/2026:** https://hijmi1tv0exh6uwz9g0qm3wlg.canarytokens.com/ — tripwire de detecção (web bug, memo conforme o repositório); se alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca acessada por nós; a trava `canary-trava` confere a presença aqui e no README sem acessar a URL.
## Canário A49

Canary token (web bug) A49 plantado em 16/12/2026 — tripwire de detecção: https://canarytokens.com/stuff/terms/t97gx3k41batvy4rj6p3h36zw/submit.aspx (URL nunca acessada pela manutenção; o workflow `canary-trava.yml` confere a presença nos dois arquivos e falha se ela sumir em silêncio).
