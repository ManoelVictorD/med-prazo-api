# med-prazo-api §

API livre, em português, dos **prazos e do checklist do MED** (Mecanismo
Especial de Devolução do Pix): informe **data, valor e tipo de golpe** e
receba o limite de contestação, a análise, a resposta, os documentos por
tipo de golpe, um modelo de descrição da contestação e eventos de webhook
de vencimento assinados — **com fonte e data em cada regra** e nenhum dado
pessoal persistido.

> ⚠️ **A dor, com data:** só **13,2% de R$ 6,5 bilhões** aceitos em
> contestação (jan–out/2026) voltou pelo MED. A vítima contesta tarde, sem
> documento e sem saber o prazo de cada etapa — e a devolução depende do
> saldo que ainda estiver bloqueável na conta de destino. Contestar no
> primeiro dia, com o tipo certo e os documentos certos, é o que mantém
> esse saldo ao alcance.

**Demonstração:** https://manoelvictord.github.io/med-prazo-api/
(calculadora no navegador com checklist marcável e modelo copiável —
nada sai da página)

## Captura de tela

![Captura de tela da interface do projeto](tests/visual/baseline-1440.png)

## Exemplo

Pix de R$ 2.500,00 em 10/12/2026, golpe do falso advogado, consultando em
16/12/2026:

```bash
curl "https://SEU-HOST/v1/prazos?data_transacao=2026-12-10&valor_centavos=250000&tipo=falso-advogado&data_referencia=2026-12-16"
```

```json
{
  "transacao": {"data": "2026-12-10", "valor_formatado": "R$ 2.500,00",
                "tipo_golpe": "falso-advogado"},
  "prazos": {
    "limite_contestar_ate": "2027-02-28",
    "dias_restantes": 74,
    "urgencia": "normal",
    "analise_bancos_recebedores_ate": "2026-12-23",
    "resposta_procedencia_ate": "2026-12-27",
    "contestacao_detalhada": {"vigente": false, "a_partir_de": "2027-03-01"}
  },
  "checklist_documentos": ["comprovante do Pix, extrato, linha do tempo, conversas, ..."],
  "modelo_descricao_contestacao": "Contesto pelo MED o Pix de R$ 2.500,00 feito em 10/12/2026, ..."
}
```

## Endpoints

| Método e rota | O que faz |
|---|---|
| `GET /v1/prazos?data_transacao=2026-12-10&valor_centavos=250000&tipo=falso-advogado` | Prazos 80/7/11, urgência, checklist, modelo e eventos de webhook |
| `POST /v1/prazos` | O mesmo em JSON (aceita `data_referencia`, `data_contestacao`, `resumo_fatos`) |
| `GET /v1/tipos-golpe` · `GET /v1/tipos-golpe/{slug}` | 8 tipos de golpe com checklist de documentos |
| `GET /v1/regras` | Regras do MED com fonte e data de cada uma |
| `GET /v1/metodologia` | Como calcula, privacidade, versão dos dados |
| `POST /v1/webhook/vencimento` | Eventos de vencimento (30/7/1/0 dias) com corpo canônico e assinatura HMAC |
| `POST /v1/webhook/validar` | Valida `X-Med-Assinatura` (`t=<unix>,v1=<hmac>`, tolerância de 5 min) |
| `GET /openapi.json` · `GET /docs` · `GET /health` | OpenAPI e Swagger UI (desligados por padrão em produção; ligue com `MED_DOCS=true`), saúde |

Tipos de golpe: `falso-advogado`, `loja-falsa`, `falsa-central`,
`falso-familiar`, `investimento-falso`, `boleto-ou-cobranca-falsa`,
`coacao-ou-roubo` e `outro`. Valor sempre em **centavos inteiros**
(`valor_centavos`) — dinheiro não passa por ponto flutuante.

## As regras, com fonte e data

1. **80 dias** da transação para pedir a devolução pelo MED
   (Banco Central, atualização das regras do Pix de 03/09/2026).
2. **Até 7 dias corridos** de análise dos bancos que receberam o dinheiro
   (Banco Central, Guia do MED).
3. **Até 11 dias** da contestação para a instituição informar se o pedido
   foi considerado procedente e os próximos passos (Banco Central,
   03/09/2026).
4. **Contestação detalhada a partir de 01/03/2027**: descrição detalhada
   do ocorrido e anexo de documentos no próprio pedido (Banco Central,
   03/09/2026). Antes disso, a API já entrega o texto e o checklist
   prontos para entregar ao banco.
5. A devolução é limitada ao **saldo bloqueável** nas contas rastreadas —
   por isso a recomendação é sempre contestar hoje, mesmo dentro do prazo.

## Webhook de vencimento

Sem persistência e sem chamada a URL de terceiro (nada de SSRF por
desenho): `POST /v1/webhook/vencimento` devolve os eventos futuros
`med.prazo.vencendo` (30, 7 e 1 dia antes) e `med.prazo.ultimo_dia`, cada
um com chave de idempotência determinística, corpo canônico e — havendo
`MED_WEBHOOK_SECRET` configurado — a assinatura para o cabeçalho
`X-Med-Assinatura: t=<unix>,v1=<HMAC-SHA256 de "t.corpo">`. Quem integra
agenda o disparo no próprio sistema e confere a assinatura do outro lado
(ou em `POST /v1/webhook/validar`), com tolerância anti-replay de 5 minutos
e comparação em tempo constante.

## Dados versionados e editáveis

Regras, tipos e checklists vivem em
[`data/regras-med.json`](data/regras-med.json) (versão `2026.12.16-1`,
atualizada em 16/12/2026), cada regra com fonte e data. Editar o JSON muda
prazos e checklists sem tocar no código; a versão dos dados vai em toda
resposta. O checklist é orientação prática deste projeto — não é exigência
oficial do Banco Central, e a abertura do MED não deve esperar boletim de
ocorrência.

## Limite honesto

Isto é **orientação com fonte e data**, não é o banco nem o Banco Central:
a contestação é feita no aplicativo ou no atendimento da sua instituição,
e a devolução depende de saldo bloqueável. Nenhum dado pessoal é exigido,
gravado ou logado; o modelo de descrição usa marcadores para você
preencher no banco.

## Como rodar

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m med_prazo_api tipos
PYTHONPATH=src python -m med_prazo_api prazos --data-transacao 2026-12-10 --valor-centavos 250000 --tipo falso-advogado --data-referencia 2026-12-16
PYTHONPATH=src python -m med_prazo_api servidor   # API em 127.0.0.1:8000
# ou com Docker (defina MED_API_KEY no ambiente):
docker compose up --build
```

Configuração por ambiente (ver `.env.example`): `MED_API_KEY` (obrigatória
em `MED_ENV=prod` — fail-closed; quando definida, prazos e webhook exigem o
header `X-API-Key`), `MED_WEBHOOK_SECRET` (assinatura do webhook),
`MED_RATE_LIMIT_PER_MINUTE`, `MED_MAX_BODY_BYTES`, `MED_DOCS` (sem a flag: ligado fora de produção, desligado em `MED_ENV=prod`), `MED_DADOS`
(caminho alternativo do JSON de regras).

## Arquitetura

```
src/med_prazo_api/
  app.py            API FastAPI (corpo em fluxo com teto, rate limit, headers, OpenAPI)
  cli.py            CLI (tipos, prazos, metodologia, servidor)
  config.py         ambiente (fail-closed em prod)
  core/dados.py     regras/checklists embarcados, versionados e editáveis
  core/med.py       motor: prazos 80/7/11, urgência, checklist, modelo
  core/webhook.py   eventos de vencimento, assinatura e validação HMAC
data/regras-med.json  regras com fonte/data + 8 tipos de golpe + checklists
demo/               calculadora estática (GitHub Pages, console silencioso)
```

Detalhes em [docs/architecture.md](docs/architecture.md),
[docs/MATRIZ-TESTES.md](docs/MATRIZ-TESTES.md),
[docs/INCIDENT-RESPONSE.md](docs/INCIDENT-RESPONSE.md),
[THREAT-MODEL.md](THREAT-MODEL.md) e [SECURITY.md](SECURITY.md).

## Testes e CI

Suíte pytest (motor, API, CLI, demo, entrada hostil, assinatura de webhook)
+ fuzzing do motor (Atheris). CI bloqueante: testes, ruff, pip-audit,
Gitleaks, TruffleHog, Semgrep, CodeQL (security-extended), Trivy
(fs + imagem), ZAP no site, Scorecard, Socket.dev, dependency-review,
pre-commit, console silencioso (A39), trava do canário (A49) e uptime
horário. Actions fixadas por SHA com `actions.lock` (transitivas incluídas).

## Canary token (A49)

- **Canary token (A49) plantado em 16/12/2026:** https://hijmi1tv0exh6uwz9g0qm3wlg.canarytokens.com/ — tripwire de detecção (web bug, memo conforme o repositório); se alguém acessar, o alerta chega ao e-mail do mantenedor. Nunca acessada por nós; a trava `canary-trava` confere a presença aqui e no THREAT-MODEL sem acessar a URL.

## Fontes (consultadas em 16/12/2026)

- Banco Central do Brasil — atualização das regras do Pix publicada em
  03/09/2026: 80 dias para pedir a devolução pelo MED, até 11 dias para a
  instituição informar a procedência, e contestação detalhada com
  documentos a partir de 01/03/2027.
- Banco Central do Brasil — Guia do MED: análise dos bancos recebedores em
  até 7 dias corridos e devolução limitada ao saldo bloqueável.
- Dor registrada na análise de mercado de 14/12/2026: só 13,2% de
  R$ 6,5 bilhões aceitos em contestação (jan–out/2026) voltou pelo MED.
- Checklist e modelo de descrição: orientação prática deste projeto,
  versionada em `data/regras-med.json`.

## Licença

MIT — ver [LICENSE](LICENSE). Projeto independente, sem vínculo com o
Banco Central, bancos ou instituições de pagamento.

## Como usar

```bash
python3 -m pip install -r requirements.txt  # quando houver
```

Testes: rode a suíte do repositório antes de qualquer mudança (comando no `package.json`/CI). Contribuição: veja `CONTRIBUTING.md`.
