"""Motor do MED: prazos, checklist por tipo de golpe e modelo de contestação.

Determinístico e sem persistência: data/valor/tipo entram, prazos com
fonte e data saem. Nenhum dado pessoal é exigido, gravado ou logado —
o modelo de descrição usa marcadores para a pessoa preencher no banco.
"""

from __future__ import annotations

import re
from datetime import date, timedelta
from typing import Any

from . import dados
from .webhook import montar_eventos

AVISO = (
    "Orientação prática com fonte e data, não é o banco nem o Banco Central: "
    "a contestação é feita no aplicativo ou no atendimento da sua instituição. "
    "A devolução depende de saldo bloqueável nas contas rastreadas — contestar "
    "no primeiro dia é o que preserva esse saldo."
)
VALOR_MAX_CENTAVOS = 100_000_000_000  # R$ 1 bilhão: acima disso é erro de digitação
DATA_MIN = date(2020, 11, 16)  # lançamento do Pix
DATA_MAX = date(2100, 1, 1)
_CONTROLE = re.compile(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]")


class EntradaInvalida(ValueError):
    """Entrada fora do domínio — mensagem segura, sem eco do valor bruto."""


def _validar_data(valor: date, campo: str) -> date:
    if not isinstance(valor, date) or not (DATA_MIN <= valor <= DATA_MAX):
        raise EntradaInvalida(f"{campo} fora do intervalo aceito (2020-11-16 a 2100-01-01)")
    return valor


def _validar_valor(valor_centavos: int) -> int:
    if isinstance(valor_centavos, bool) or not isinstance(valor_centavos, int):
        raise EntradaInvalida("valor_centavos deve ser inteiro (centavos, sem ponto flutuante)")
    if not (1 <= valor_centavos <= VALOR_MAX_CENTAVOS):
        raise EntradaInvalida("valor_centavos fora do intervalo aceito (1 a 100000000000)")
    return valor_centavos


def formatar_brl(valor_centavos: int) -> str:
    reais, centavos = divmod(valor_centavos, 100)
    inteiro = f"{reais:,}".replace(",", ".")
    return f"R$ {inteiro},{centavos:02d}"


def _limpar_resumo(resumo: str | None) -> str:
    if resumo is None:
        return ""
    if not isinstance(resumo, str) or len(resumo) > 1000:
        raise EntradaInvalida("resumo_fatos deve ser texto de até 1000 caracteres")
    limpo = _CONTROLE.sub("", resumo).strip()
    if "http://" in limpo.lower() or "https://" in limpo.lower():
        raise EntradaInvalida("resumo_fatos não deve conter links; descreva os fatos")
    return limpo


def checklist(tipo_slug: str) -> list[dict[str, Any]]:
    tipo = dados.buscar_tipo(tipo_slug)
    if tipo is None:
        raise EntradaInvalida("tipo de golpe desconhecido; consulte GET /v1/tipos-golpe")
    vistos: set[str] = set()
    resultado: list[dict[str, Any]] = []
    for origem, itens in (("base", dados.documentos_base()), (tipo["slug"], tipo["checklist"])):
        for item in itens:
            chave = item["item"].lower()
            if chave in vistos:
                continue
            vistos.add(chave)
            resultado.append({**item, "origem": origem})
    return resultado


def modelo_descricao(
    *, tipo_nome: str, data_transacao: date, valor_centavos: int, resumo_fatos: str
) -> str:
    fatos = resumo_fatos or (
        "[descreva em ordem: como o contato começou, o que foi prometido/pedido, "
        "o que você fez e quando percebeu o golpe]"
    )
    return (
        f"Contesto pelo MED o Pix de {formatar_brl(valor_centavos)} feito em "
        f"{data_transacao.strftime('%d/%m/%Y')}, às [hora], para a chave [chave de destino], "
        f"em nome de [nome de quem recebeu, como aparece no comprovante].\n\n"
        f"Tipo de golpe: {tipo_nome}.\n\n"
        f"O que aconteceu: {fatos}\n\n"
        "Anexei o comprovante da transação, o extrato e os registros do contato "
        "(conversas, números/perfis e horários). Peço a abertura imediata da "
        "recuperação de valores, o bloqueio do saldo nas contas rastreadas e o "
        "número de protocolo desta contestação."
    )


def calcular_prazos(
    *,
    data_transacao: date,
    valor_centavos: int,
    tipo: str,
    data_referencia: date | None = None,
    data_contestacao: date | None = None,
    resumo_fatos: str | None = None,
) -> dict[str, Any]:
    transacao = _validar_data(data_transacao, "data_transacao")
    valor = _validar_valor(valor_centavos)
    referencia = _validar_data(data_referencia or date.today(), "data_referencia")
    if referencia < transacao:
        raise EntradaInvalida("data_referencia anterior à data da transação")
    tipo_info = dados.buscar_tipo(str(tipo or ""))
    if tipo_info is None:
        raise EntradaInvalida("tipo de golpe desconhecido; consulte GET /v1/tipos-golpe")
    resumo = _limpar_resumo(resumo_fatos)

    regra_contestar = dados.regra("contestar-80-dias")
    regra_analise = dados.regra("analise-7-dias")
    regra_resposta = dados.regra("resposta-11-dias")
    regra_detalhada = dados.regra("contestacao-detalhada-2027")
    limite = transacao + timedelta(days=int(regra_contestar["prazo_dias"]))
    dias_restantes = (limite - referencia).days
    if dias_restantes < 0:
        status, urgencia = "prazo_vencido", "vencido"
    elif dias_restantes == 0:
        status, urgencia = "ultimo_dia", "critica"
    elif dias_restantes <= 7:
        status, urgencia = "dentro_do_prazo", "critica"
    elif dias_restantes <= 30:
        status, urgencia = "dentro_do_prazo", "alta"
    else:
        status, urgencia = "dentro_do_prazo", "normal"

    contestacao = None
    if data_contestacao is not None:
        contestacao = _validar_data(data_contestacao, "data_contestacao")
        if contestacao < transacao:
            raise EntradaInvalida("data_contestacao anterior à data da transação")
    base_analise = contestacao or referencia
    analise_ate = base_analise + timedelta(days=int(regra_analise["prazo_dias"]))
    resposta_ate = base_analise + timedelta(days=int(regra_resposta["prazo_dias"]))
    detalhada_vigente = referencia >= date.fromisoformat(regra_detalhada["vigencia"])

    if status == "prazo_vencido":
        recomendacao = (
            "O prazo de 80 dias do MED venceu. Procure mesmo assim o banco e registre "
            "reclamação formal, Procon e boletim de ocorrência: fora do MED ainda há "
            "caminhos, mas a devolução automática não está mais disponível."
        )
    elif contestacao is not None:
        recomendacao = (
            "Contestação registrada: acompanhe pelo protocolo, responda pedidos de "
            "documento no mesmo dia e cobre a resposta dentro dos 11 dias."
        )
    else:
        recomendacao = (
            "Conteste hoje, no aplicativo do banco, na área Pix: cada dia de espera é "
            "saldo que pode sair da conta de destino antes do bloqueio."
        )

    return {
        "transacao": {
            "data": transacao.isoformat(),
            "valor_centavos": valor,
            "valor_formatado": formatar_brl(valor),
            "tipo_golpe": tipo_info["slug"],
            "tipo_golpe_nome": tipo_info["nome"],
        },
        "prazos": {
            "limite_contestar_ate": limite.isoformat(),
            "dias_restantes": dias_restantes,
            "status": status,
            "urgencia": urgencia,
            "data_referencia": referencia.isoformat(),
            "data_contestacao": contestacao.isoformat() if contestacao else None,
            "contestacao_dentro_do_prazo": (contestacao <= limite) if contestacao else None,
            "analise_bancos_recebedores_ate": analise_ate.isoformat(),
            "resposta_procedencia_ate": resposta_ate.isoformat(),
            "base_calculo_analise": (
                "data_contestacao" if contestacao else "projecao_se_contestar_na_referencia"
            ),
            "contestacao_detalhada": {
                "vigente": detalhada_vigente,
                "a_partir_de": regra_detalhada["vigencia"],
                "orientacao": (
                    "Descreva em detalhe e anexe os documentos do checklist no próprio pedido."
                    if detalhada_vigente
                    else "A descrição detalhada com anexos entra em 01/03/2027; já prepare "
                    "o texto e os documentos do checklist para entregar ao banco."
                ),
            },
        },
        "recomendacao": recomendacao,
        "checklist_documentos": checklist(tipo_info["slug"]),
        "modelo_descricao_contestacao": modelo_descricao(
            tipo_nome=tipo_info["nome"],
            data_transacao=transacao,
            valor_centavos=valor,
            resumo_fatos=resumo,
        ),
        "webhook_vencimento": {
            "eventos": montar_eventos(
                data_transacao=transacao,
                limite_contestar=limite,
                tipo=tipo_info["slug"],
                valor_centavos=valor,
                referencia=referencia,
            ),
            "assinatura": "HMAC-SHA256 no cabeçalho X-Med-Assinatura (t=<unix>,v1=<hex>); "
            "gere e valide em POST /v1/webhook/vencimento e POST /v1/webhook/validar",
        },
        "regras_aplicadas": [
            regra_contestar,
            regra_analise,
            regra_resposta,
            regra_detalhada,
            dados.regra("devolucao-saldo-bloqueado"),
        ],
        "versao_dados": dados.metadados()["versao_dados"],
        "natureza": dados.metadados()["natureza"],
        "aviso": AVISO,
    }


def metodologia() -> dict[str, Any]:
    meta = dados.metadados()
    return {
        **meta,
        "regras": dados.regras(),
        "tipos_golpe": [
            {"slug": t["slug"], "nome": t["nome"], "descricao": t["descricao"]}
            for t in dados.tipos_golpe()
        ],
        "como_calcula": [
            "limite_contestar_ate = data_transacao + 80 dias",
            "analise_bancos_recebedores_ate = contestação (ou projeção) + 7 dias corridos",
            "resposta_procedencia_ate = contestação (ou projeção) + 11 dias",
            "urgência: crítica até 7 dias restantes, alta até 30, normal acima",
            "checklist = documentos base + documentos do tipo de golpe, sem duplicar",
        ],
        "privacidade": "Sem cadastro e sem persistência: nada do pedido é gravado ou logado.",
        "aviso": AVISO,
    }
