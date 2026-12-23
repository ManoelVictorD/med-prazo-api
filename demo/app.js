/* med-prazo-api — demo no navegador, espelhando o motor (80/7/11 dias,
   contestação detalhada a partir de 2027-03-01). Saída só via textContent. */
"use strict";
const $ = (id) => document.getElementById(id);
let dados = null;

function parseData(valor) {
  const partes = String(valor || "").split("-").map(Number);
  if (partes.length !== 3 || partes.some(Number.isNaN)) return null;
  return new Date(Date.UTC(partes[0], partes[1] - 1, partes[2]));
}
function iso(data) { return data.toISOString().slice(0, 10); }
function br(data) { return iso(data).split("-").reverse().join("/"); }
function somaDias(data, dias) { return new Date(data.getTime() + dias * 86400000); }
function formatarBRL(centavos) {
  return (centavos / 100).toLocaleString("pt-BR", { style: "currency", currency: "BRL" });
}
function tipoAtual() {
  return dados.tipos_golpe.find((t) => t.slug === $("tipo").value) || dados.tipos_golpe[0];
}
function checklistCompleto(tipo) {
  const vistos = new Set(); const saida = [];
  for (const item of [...dados.documentos_base, ...tipo.checklist]) {
    if (vistos.has(item.item)) continue;
    vistos.add(item.item); saida.push(item);
  }
  return saida;
}

function calcular() {
  const erro = $("erro"); erro.textContent = "";
  const transacao = parseData($("data-transacao").value);
  const referencia = parseData($("data-referencia").value);
  const contestacao = parseData($("data-contestacao").value);
  const valorCentavos = Math.round(Number($("valor").value) * 100);
  if (!transacao || !referencia || !(valorCentavos >= 1)) {
    erro.textContent = "Preencha data do Pix, valor e data de referência válidos.";
    return;
  }
  if (referencia < transacao) {
    erro.textContent = "A data de referência não pode ser anterior à do Pix.";
    return;
  }
  const tipo = tipoAtual();
  const limite = somaDias(transacao, 80);
  const restantes = Math.round((limite - referencia) / 86400000);
  const base = contestacao || referencia;
  const analise = somaDias(base, 7);
  const resposta = somaDias(base, 11);
  const detalhadaVigente = referencia >= parseData("2027-03-01");
  let urgencia = "normal";
  if (restantes < 0) urgencia = "prazo vencido";
  else if (restantes <= 7) urgencia = "crítica";
  else if (restantes <= 30) urgencia = "alta";

  $("selo-urgencia").textContent = "urgência " + urgencia;
  $("barra-tempo").style.width = Math.min(100, Math.max(0, (80 - restantes) / 80 * 100)) + "%";
  $("prazo-limite").textContent = br(limite);
  $("prazo-restantes").textContent = restantes < 0 ? "venceu há " + (-restantes) + " dia(s)" : restantes + " dia(s)";
  $("prazo-analise").textContent = br(analise);
  $("prazo-resposta").textContent = br(resposta);
  $("prazo-detalhada").textContent = detalhadaVigente
    ? "vigente: descreva e anexe no pedido"
    : "a partir de 01/03/2027 — já prepare texto e documentos";
  $("recomendacao").textContent = restantes < 0
    ? "O prazo de 80 dias do MED venceu. Procure mesmo assim o banco com reclamação formal, Procon e boletim de ocorrência."
    : contestacao
      ? "Contestação registrada: acompanhe pelo protocolo e cobre a resposta dentro dos 11 dias."
      : "Conteste hoje, no aplicativo do banco, na área Pix: cada dia de espera é saldo que pode sair da conta de destino antes do bloqueio.";

  const lista = $("checklist"); lista.replaceChildren();
  const itens = checklistCompleto(tipo);
  itens.forEach((item) => {
    const li = document.createElement("li");
    const caixa = document.createElement("input"); caixa.type = "checkbox";
    caixa.setAttribute("aria-label", "Marcar como reunido: " + item.item);
    caixa.addEventListener("change", atualizarProgresso);
    const texto = document.createElement("span");
    const titulo = document.createElement("strong"); titulo.textContent = item.item;
    const marca = document.createElement("span");
    marca.className = "marca-obrigatorio";
    marca.textContent = item.obrigatorio ? " obrigatório" : " se tiver";
    const porque = document.createElement("small"); porque.textContent = item.porque;
    texto.append(titulo, marca, porque);
    li.append(caixa, texto); lista.append(li);
  });
  atualizarProgresso();

  const resumo = $("resumo").value.trim() ||
    "[descreva em ordem: como o contato começou, o que foi prometido/pedido, o que você fez e quando percebeu o golpe]";
  $("modelo").textContent =
    "Contesto pelo MED o Pix de " + formatarBRL(valorCentavos) + " feito em " + br(transacao) +
    ", às [hora], para a chave [chave de destino], em nome de [nome de quem recebeu, como aparece no comprovante].\n\n" +
    "Tipo de golpe: " + tipo.nome + ".\n\nO que aconteceu: " + resumo + "\n\n" +
    "Anexei o comprovante da transação, o extrato e os registros do contato (conversas, números/perfis e horários). " +
    "Peço a abertura imediata da recuperação de valores, o bloqueio do saldo nas contas rastreadas e o número de protocolo desta contestação.";

  const eventos = [30, 7, 1, 0].map((marco) => ({ marco, quando: somaDias(limite, -marco) }))
    .filter((e) => e.quando >= referencia)
    .map((e) => (e.marco === 0 ? "med.prazo.ultimo_dia" : "med.prazo.vencendo") +
      "  disparar em " + iso(e.quando) + "  (" + e.marco + " dia(s) para o limite)");
  $("webhook").textContent = eventos.length
    ? eventos.join("\n") + "\nAssinatura: X-Med-Assinatura: t=<unix>,v1=<HMAC-SHA256 de t.corpo>"
    : "Sem eventos futuros: o prazo já venceu.";
}

function atualizarProgresso() {
  const caixas = [...document.querySelectorAll("#checklist input[type=checkbox]")];
  const marcados = caixas.filter((c) => c.checked).length;
  $("checklist-progresso").textContent = caixas.length ? "(" + marcados + "/" + caixas.length + " reunidos)" : "";
}

function exemplo(nome) {
  const hoje = new Date(); const hojeUtc = new Date(Date.UTC(hoje.getFullYear(), hoje.getMonth(), hoje.getDate()));
  $("data-referencia").value = iso(hojeUtc);
  $("data-contestacao").value = "";
  if (nome === "advogado") {
    $("data-transacao").value = iso(somaDias(hojeUtc, -1));
    $("valor").value = "2500"; $("tipo").value = "falso-advogado";
  } else if (nome === "loja") {
    $("data-transacao").value = iso(somaDias(hojeUtc, -60));
    $("valor").value = "389.90"; $("tipo").value = "loja-falsa";
  } else {
    $("data-transacao").value = iso(somaDias(hojeUtc, -80));
    $("valor").value = "1200"; $("tipo").value = "falsa-central";
  }
  calcular();
}

async function iniciar() {
  const erro = $("erro");
  const carregando = document.createElement("p");
  carregando.className = "estado-carregando";
  carregando.dataset.estado = "carregando";
  carregando.setAttribute("role", "status");
  carregando.setAttribute("aria-busy", "true");
  carregando.textContent = "Carregando os prazos do MED…";
  // Fora do fluxo: o aviso de carregamento nao empurra o formulario nem
  // os paineis abaixo (CLS medido de 0,1525 em 1920px em 2026-12-23).
  erro.closest(".painel").append(carregando);
  try {
    const resposta = await fetch("demo-data.json");
    if (!resposta.ok) throw new Error("dados indisponíveis");
    dados = await resposta.json();
  } catch {
    carregando.remove();
    erro.textContent = "Erro: não foi possível carregar os dados do MED. Nenhum prazo é afirmado sem a base — recarregue a página para tentar de novo.";
    return;
  }
  carregando.remove();
  $("versao-dados").textContent = dados.versao_dados;
  $("contador-tipos").textContent = String(dados.tipos_golpe.length);
  const seletor = $("tipo");
  // Opcoes ja vem pre-renderizadas no HTML (sem salto de layout nem
  // pagina vazia sem JavaScript); so popula se vierem ausentes.
  if (seletor.options.length === 0) for (const tipo of dados.tipos_golpe) {
    const opcao = document.createElement("option");
    opcao.value = tipo.slug; opcao.textContent = tipo.nome;
    seletor.append(opcao);
  }
  const hoje = new Date();
  $("data-referencia").value = iso(new Date(Date.UTC(hoje.getFullYear(), hoje.getMonth(), hoje.getDate())));
  $("data-transacao").value = iso(somaDias(parseData($("data-referencia").value), -6));
  $("formulario").addEventListener("submit", (evento) => { evento.preventDefault(); calcular(); });
  document.querySelectorAll(".atalhos button").forEach((botao) =>
    botao.addEventListener("click", () => exemplo(botao.dataset.exemplo)));
  $("botao-copiar").addEventListener("click", async () => {
    try {
      await navigator.clipboard.writeText($("modelo").textContent);
      $("copiado").textContent = "modelo copiado";
    } catch {
      $("copiado").textContent = "selecione o texto e copie manualmente";
    }
  });
  calcular();
}
iniciar();
