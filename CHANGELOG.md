# Changelog — med-prazo-api

## [Não lançado]

### Adicionado
- Elevações ESP-01–21 aplicadas (2026-12-18): molde universal de especialistas, catálogo de boas práticas por disciplina, release fechada com SBOM/atestação, acessibilidade de teclado e transversal de repositório.

## 1.0.0 — 2026-12-16

- Lançamento: API livre de prazos e checklist do MED do Pix por tipo de
  golpe (80 dias para contestar, análise em até 7 dias, resposta em até
  11 dias, contestação detalhada a partir de 01/03/2027), com fonte e
  data em cada regra.
- Base embarcada versionada e editável (`data/regras-med.json`, versão
  2026.12.16-1): 5 regras com fonte/data, 8 tipos de golpe e checklist de
  documentos por tipo.
- Endpoints `GET/POST /v1/prazos`, `/v1/tipos-golpe`, `/v1/regras`,
  `/v1/metodologia`, webhook de vencimento assinado
  (`POST /v1/webhook/vencimento` + `/v1/webhook/validar`) e OpenAPI.
- Modelo de descrição da contestação com marcadores (sem dado pessoal
  persistido) e demo interativa no GitHub Pages.
