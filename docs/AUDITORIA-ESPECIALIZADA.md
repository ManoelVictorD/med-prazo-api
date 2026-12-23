# Auditoria especializada — ondas de design 2026-12-16

Registro por projeto dos vereditos AUD-01..AUD-09 (auditores especializados,
ordem do Manoel 2026-12-16 11:29–11:37: reprova e corrige na mesma passada,
tolerância zero). Evidência visual (screenshot antes/depois desktop, tablet
e mobile, olhados com rubrica) arquivada no workspace do programa
(`hidden_files/design-2026-12-16/med-prazo-api/`).

## Onda 1 — erro corrigido em 2026-12-16

Erro: padrão repetido de IA, sem erro grosseiro na primeira tela
Correção: camada de personalidade onda 3 com motivo do domínio
Regressão: tests/design-personalidade.*

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | NÃO PASSA — onda 2/3 | Arquétipo ainda é o esqueleto repetido do acervo; personalidade distinta é a onda 2 (famílias gêmeas) e a elevação ao teto é a onda 3, com dono e contagem no registro de ondas. Não declarado impecável. |
| AUD-02 Layout visual | PASSA (onda 1) | Screenshot antes/depois nos 3 tamanhos olhado; asserções: sem sobreposição, sem fora de card, sem corte, overflow horizontal zero nos 3 tamanhos. |
| AUD-03 UX/responsivo | NÃO PASSA — onda 3 | Responsivo sem quebra após a correção, mas navegação/imersão próprias são a onda 3. |
| AUD-04 Acessibilidade/performance | PASSA (onda 1) | Sem violação nova introduzida; ferramentas do repo (axe/console) verdes no CI. |
| AUD-05 Front-end/console | PASSA (onda 1) | Console zero nos 3 tamanhos na captura pós-correção; regressão nomeada pelo erro real. |
| AUD-06 Back-end/dados/segurança | PASSA (onda 1) | Sem mudança de contrato/dado; suíte do repo verde. |
| AUD-07 Full stack | PASSA (onda 1) | Fluxo principal exercitado na captura; suíte verde. |
| AUD-08 Arsenal aplicado | NÃO PASSA — onda 3 | Elo referência→decisão→evidência entra com a direção de arte da onda 3. |
| AUD-09 Cético | PASSA (onda 1) | Re-captura pós-correção conferida contra o erro nomeado; nenhum PASSA acima sem evidência. |

## Fechamento ondas 1–3 — AUD-01/03/08 (16/12/2026)

Base auditada: HEAD `a33458e` (relido ao vivo antes deste commit de
fechamento). Folha de contato comparativa nova das 86 interfaces
(desktop+mobile, folha 05) olhada item a item; vizinhos mais
parecidos e diferenciação em `docs/DESIGN.md`.

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-01 Design/personalidade | PASSA | Motivo próprio (prazo de remédio) na folha de contato 05; vizinhos nomeados em `docs/DESIGN.md` com diferenciação de motivo/composição/cabeçalho; sem hero gradiente genérico nem emoji-iconografia como estrutura. |
| AUD-03 UX/responsivo | PASSA | Roteiro nos 3 viewports (carga, foco de teclado, rolagem e retorno): desktop: HTTP 200, 22 elementos interativos, foco de teclado em BUTTON:Loja falsa · há 60 dias, overflow 0px, erros de console 0; tablet: HTTP 200, 22 elementos interativos, foco de teclado em BUTTON:Loja falsa · há 60 dias, overflow 0px, erros de console 0; mobile: HTTP 200, 22 elementos interativos, foco de teclado em BUTTON:Loja falsa · há 60 dias, overflow 0px, erros de console 0. Captura pós-correção: desktop: overflow 0px, erros de console 0; tablet: overflow 0px, erros de console 0; mobile: overflow 0px, erros de console 0. |
| AUD-08 Arsenal aplicado | PASSA | Cadeia referência→decisão→evidência em `docs/DESIGN.md` (baseline A92–A106, WCAG 2.2 AA, material do domínio; dashboard genérico rejeitado com motivo). |

## Onda G5 — classes novas (2026-12-19)

Correção das classes `wf-codeql-linguagens` e `gh-workflows-ativos` da auditoria intermediária de 2026-12-19: CodeQL em matriz com todas as linguagens presentes (`javascript-typescript`, `python`), `queries: security-extended` e `category: "/language:${{ matrix.language }}"` por linguagem, para nenhuma linguagem com código ficar sem SAST e nenhum alerta ficar sem fechamento por falta de análise. Workflow `CI` desativado manualmente reativado via API (`PUT actions/workflows/<id>/enable`, HTTP 204) antes do push; CI reativado roda neste HEAD. Scripts `format-check`/`lint-real` sem TOCTOU onde presentes: travessia por `Dirent`, symlink não seguido e leitura pelo descritor (`openSync` + `readFileSync(fd)`), sem `statSync` antes de ler (CodeQL `js/file-system-race`).

| Auditor | Veredito | Evidência |
|---|---|---|
| AUD-06 Back-end/segurança | PASSA | Matriz CodeQL cobre `javascript-typescript`, `python` com security-extended e categoria própria; race de sistema de arquivos removida sem supressão |
| AUD-08 Arsenal aplicado | PASSA | Regras incorporadas: toda linguagem presente entra na matriz CodeQL; workflow desativado é falha a corrigir na mesma passada, nunca estado aceito |
| AUD-09 Cético | PASSA | Diff conferido arquivo a arquivo contra o HEAD sincronizado; nenhum gate enfraquecido; CI@HEAD e alertas relidos ao vivo após o push |

AUD PASSA — Onda G5, 2026-12-19.

## Onda H2 — fechamento auditoria 2026-12-19

Causa do CI vermelho no HEAD `22c4cd9`: `ruff format --check` reprovou
`src/med_prazo_api/app.py` (linha em branco duplicada antes do middleware
de observabilidade). Correcao: formatacao aplicada, sem mudanca de
comportamento e sem enfraquecer gate.

| Auditor | Veredito | Evidencia |
|---|---|---|
| AUD-06 Back-end/seguranca | PASSA | Diff so de formatacao; `ruff check` ja passava no run falhado |
| AUD-09 Cetico | PASSA | Log do job falhado lido; causa nomeada e corrigida na mesma passada |

AUD PASSA — Onda H2, 2026-12-19.

## AUD-04 CLS corrigido em 2026-12-23

Entrada real medida: `demo/index.html`, o artefato que o workflow
`pages.yml` publica no GitHub Pages (path `demo`, sem build). A captura
ao vivo sob interceptacao apontou CLS de 0,157 em 1920px; a medicao
local da mesma entrada reproduziu 0,1525 em 1920x1080.

Causa (classe F103): o aviso de carregamento era inserido e removido
no fluxo do formulario enquanto `demo-data.json` era buscado. Inserir
empurrava o botao e o painel de prazos para baixo; remover puxava de
volta. Em 1920px o painel deslocado ocupava grande parte da tela e o
salto somou 0,1525, acima do teto de 0,1.

Correcao: o aviso de carregamento flutua sobre o painel
(`position: absolute`, fora do fluxo) e o estado inicial vem
pre-renderizado no HTML (opcoes do seletor de tipo de golpe, contador
de tipos, versao dos dados, selo de urgencia e recomendacao padrao),
sem mudar identidade nem remover funcionalidade. Regressao nomeada
pelo erro: `tests/test_cls_carregando_no_fluxo.py`.

CLS por largura, antes e depois, medido localmente na entrada real
(320, 390, 430, 768, 1024, 1280, 1440 e 1920px, celular paisagem
844x390 e tablet paisagem 1024x768): 320: 0,0000 para 0,0000;
390: 0,0001 para 0,0001; 430: 0,0001 para 0,0001; 768: 0,0269 para
0,0000; 1024: 0,0001 para 0,0000; 1280: 0,0151 para 0,0000;
1440: 0,0265 para 0,0000; 1920: 0,1525 para 0,0006; celular
paisagem: 0,0000 para 0,0000; tablet paisagem: 0,0000 para 0,0000.
Com atraso de 600ms em todos os recursos que nao sao o HTML, o maior
CLS depois da correcao foi 0,0006.

Re-verificacao: overflow horizontal zero nas 10 larguras; axe sem
violacao critical ou serious em 390, 768 e 1440px (so `region`,
moderate, pre-existente); console sem erro nas 10 larguras; conteudo
presente sem JavaScript (2326 caracteres de texto, com opcoes,
contador e versao pre-renderizados).

| Auditor | Veredito | Evidencia |
|---|---|---|
| AUD-04 Acessibilidade/performance | PASSA | CLS maximo de 0,0006 nas 10 larguras apos a correcao, contra 0,1525 em 1920px antes; axe sem critical/serious; overflow zero |
| AUD-05 Front-end/console | PASSA | Console sem erro nas 10 larguras; regressao `tests/test_cls_carregando_no_fluxo.py` verde |
| AUD-09 Cetico | PASSA | Re-medicao independente com atraso de rede de 600ms confirmou CLS maximo de 0,0006 |
