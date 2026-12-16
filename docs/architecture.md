# Arquitetura — med-prazo-api

API determinística e sem estado: a resposta é função pura da entrada
(data, valor em centavos, tipo de golpe, datas de referência/contestação)
sobre dados embarcados versionados. Nada é gravado nem logado.

## Peças
- `app.py` — FastAPI: teto de corpo em fluxo, rate limit por IP, headers
  de segurança, chave opcional (obrigatória em prod), OpenAPI.
- `core/dados.py` — carrega e valida `data/regras-med.json` (cache em
  memória; caminho alternativo via `MED_DADOS`). Regra sem fonte/data não
  carrega. Dado editável sem tocar no código.
- `core/med.py` — motor: limite de 80 dias, análise +7, resposta +11,
  urgência por dias restantes, checklist base+tipo sem duplicar e modelo
  de descrição com marcadores.
- `core/webhook.py` — eventos de vencimento (30/7/1/0 dias), idempotência
  determinística, assinatura/validação HMAC-SHA256 com anti-replay. Sem
  cliente HTTP: quem integra dispara.
- `cli.py` — mesmos cálculos no terminal (tipos, prazos, metodologia).
- `demo/` — calculadora estática que espelha o motor no navegador
  (checklist marcável, modelo copiável, console silencioso A39).

## Decisões
- **Dinheiro em centavos inteiros:** ponto flutuante não entra; bool é
  recusado explicitamente (em Python, `True` é `int`).
- **Fonte e data em cada regra:** a resposta carrega `regras_aplicadas` e
  `versao_dados`; norma nova é commit no JSON com versão nova.
- **Sem dado pessoal:** o modelo usa marcadores; `resumo_fatos` é opcional,
  limitado, sem links e nunca persistido.
- **Fail-closed em produção:** sem `MED_API_KEY`, a API não sobe.
- **Webhook sem SSRF:** evento assinado devolvido, nunca chamada a URL de
  terceiro a partir de entrada do usuário.
