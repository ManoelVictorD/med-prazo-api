# SLO e recuperação — med-prazo-api §

- **Objetivo:** demonstração/serviço disponível e íntegro; orçamento
  de erro mensal de 1% das verificações de uptime (quando há uptime).
- **Detecção:** workflow de uptime/console do CI; falha abre alerta e
  só fecha com recuperação verificada, nunca por silêncio.
- **Recuperação:** rollback pela release anterior (docs/ROLLBACK.md);
  dado local do usuário não é tocado pela recuperação.
- **Revisão:** SLO e orçamento revistos a cada rotação de especialistas.

## Capacidade da API de prazos (29/12/2026, A190 e A192)

Capacidade pelos tetos medidos do código: limite por IP configurável com
padrão de 120 consultas por minuto, memória de baldes limitada a 10.000
chaves com poda, corpo máximo padrão de 65.536 bytes e cálculo sem banco nem
fila, de modo que saturação devolve 429 sem degradar quem já entrou. A
corrida paralela de 29/12/2026 prova que o teto por IP é exato sob rajada.
Perda de uma instância não perde dado, porque nada é persistido; a margem
para pico é subir réplica sem estado, decisão registrada aqui em vez de
número de demanda inventado, pois não há telemetria de uso coletada. Não há
manifesto Kubernetes no repositório, buscado em 29/12/2026, logo
PodDisruptionBudget é N/A até existir carga replicada declarada.

## Quando chamar uma pessoa (ESP-20, 2026-12-30)

Aqui, pessoa só é chamada quando urgência, ação possível e impacto visível coincidem. Urgência é prazo, limite de contestação ou documento exigido saindo errado para quem ainda pode agir hoje. Ação possível é quem atender conseguir corrigir a regra, suspender a resposta ou avisar quem consome a API antes do vencimento real. Impacto visível é a vítima ou o sistema dela recebendo data que não existe no regulamento e planejando em cima dela. Webhook atrasado sem prazo errado, demonstração fora do ar e captura visual divergente não acordam ninguém; são ocorrência registrada, porque não consomem o dia de quem foi golpeado.
