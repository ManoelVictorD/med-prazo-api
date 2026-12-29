# Privacidade — med-prazo-api §

- **Telemetria de terceiros: nenhuma.** Sem analytics, pixel ou fonte
  externa rastreável na demonstração.
- **Dado local fica local.** O que a interface guarda no navegador
  (localStorage/IndexedDB, quando usa) serve só ao funcionamento no
  próprio dispositivo, com expiração e caminho de apagar/exportar na
  própria interface quando há dado do usuário.
- **Minimização:** só o campo necessário à tarefa; nada de CPF, senha
  ou dado sensível em log, URL ou armazenamento em claro.
- **Base legal e finalidade:** execução da tarefa pedida pelo usuário;
  nenhum compartilhamento com terceiros além do serviço que o próprio
  usuário configurar explicitamente.
- **Direitos:** apagar os dados locais do navegador encerra o
  tratamento local; dúvidas pelo canal do SECURITY.md.

## Prazo zero para o relato da vítima (29/12/2026, A190 e A192)

A API recebe data, valor, tipo de golpe e, opcionalmente, um resumo de fatos
para montar o modelo de contestação. Finalidade única: calcular prazos e
devolver checklist e modelo na mesma resposta. Prazo de retenção: nenhum,
porque nada do pedido é persistido nem logado com o conteúdo; terminado o
cálculo, não resta cópia nossa, e portanto não há eliminação posterior nem
conservação pelo artigo 16 da LGPD a executar. O log de observabilidade
guarda método, rota, status e duração, sem corpo. Impacto (artigos 5, XVII,
e 38): o relato de golpe pode ser dado sensível de quem pede, e é exatamente
por isso que o desenho não coleta para guardar; sem persistência, sem larga
escala sobre pessoa identificada e sem decisão automatizada sobre ela, não
há operação de risco alto remanescente que exija relatório próprio. Se um
dia houver conta ou histórico de contestações, o relatório nasce antes.
