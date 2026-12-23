# Runbook de operação: med-prazo-api

Procedimento derivado do README, dos workflows em `.github/workflows/`
e de `docs/SLO.md` e `docs/ROLLBACK.md` deste repositório. Nada aqui
foi inventado: sem endpoint, contato ou etapa que o repositório não
tenha. O canário de segurança do repositório nunca é acessado nem
citado por endereço neste roteiro.

## Escopo

API livre em português dos prazos e do checklist do MED, o
Mecanismo Especial de Devolução do Pix: data, valor e tipo de golpe
entram e saem limite de contestação, análise, resposta, documentos
por tipo, modelo de descrição e eventos de webhook de vencimento
assinados, com fonte e data em cada regra e nenhum dado pessoal
persistido. A demo é calculadora no navegador e nada sai da página.

## Subida local

```bash
pip install -r requirements.txt
PYTHONPATH=src python -m med_prazo_api tipos
PYTHONPATH=src python -m med_prazo_api servidor
docker compose up --build
```

O servidor local sobe a API em 127.0.0.1:8000, como mostra o README.

## Publicação

Push na branch principal dispara `ci.yml`, `canary-trava.yml`,
`dependency-review.yml`, `elevacao-esp.yml`, `fuzz.yml`,
`pre-commit.yml`, `scorecard.yml`, `secret-scan.yml`, `socket-pip.yml`,
`uptime.yml` e `zap.yml`. O workflow `pages.yml` publica a demo em
https://manoelvictord.github.io/med-prazo-api/, `release.yml` cuida
das releases e `atualiza-dados.yml` vigia a atualidade das regras.

## Saúde e verificação

O `docs/SLO.md` pede demonstração e serviço disponíveis e íntegros,
com orçamento de erro mensal de 1% das verificações de uptime.
Confira `uptime.yml`, a demo abrindo com console limpo e um cálculo
conferido à mão contra a regra com fonte e data exibidas.

## Incidente

- Prazo errado: trate como incidente de conteúdo, confira a regra
  na fonte citada, corrija com data nova e registre no
  `CHANGELOG.md`. Prazo vencido por regra velha é o risco central.
- Webhook sem assinatura válida: não confie no evento e confira a
  assinatura antes de qualquer ação.
- Registre o observado, o commit em produção e o horário antes de
  corrigir. Correção entra pelo fluxo normal, com CI verde, nunca por
  edição direta no artefato publicado.
- Vulnerabilidade ou segredo exposto nunca vai para issue pública:
  siga o canal privado de `SECURITY.md`.
- Roteiro geral em `docs/INCIDENT-RESPONSE.md`.

## Rollback

- Identifique a última release ou tag boa em GitHub Releases.
- Restaure o artefato dela: no Pages, redeploy do commit da tag; no
  serviço, a imagem da release, sem tocar dado do usuário.
- Verifique depois: demo abrindo, console limpo e suíte verde no
  commit restaurado.
- Registre causa e correção no `CHANGELOG.md` antes de nova release.
- Exercite este roteiro a cada release maior, como pede
  `docs/ROLLBACK.md`.

## Contatos e papéis

- Mantenedor: conta `ManoelVictorD` no GitHub, dona do repositório.
- Dúvida de uso e bug: templates de issue do repositório, sem dado
  pessoal nem segredo, conforme `SUPPORT.md`.
- Segurança: somente o relato privado descrito em `SECURITY.md`.
- Não há plantão, telefone nem e-mail de suporte publicados neste
  repositório; não prometa prazo fora de `SUPPORT.md` e `docs/SLO.md`.
