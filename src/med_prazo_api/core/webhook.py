"""Webhook de vencimento: evento pronto, assinado e validável.

A API não persiste nada nem chama URL de terceiro (sem SSRF por
desenho): ela monta os eventos de vencimento (30/7/1/0 dias antes do
limite de contestação), assina o payload com HMAC-SHA256 quando há
segredo configurado e oferece a validação da assinatura com tolerância
anti-replay. Quem integra agenda o disparo no próprio sistema e
confere a assinatura do outro lado com o mesmo segredo.
"""

from __future__ import annotations

import hashlib
import hmac
import json
from datetime import date, timedelta
from typing import Any

MARCOS_DIAS = (30, 7, 1, 0)
TOLERANCIA_REPLAY_SEGUNDOS = 300


def _chave_idempotencia(data_transacao: date, tipo: str, valor_centavos: int, marco: int) -> str:
    bruto = f"{data_transacao.isoformat()}|{tipo}|{valor_centavos}|{marco}"
    return hashlib.sha256(bruto.encode("utf-8")).hexdigest()


def montar_eventos(
    *,
    data_transacao: date,
    limite_contestar: date,
    tipo: str,
    valor_centavos: int,
    referencia: date,
) -> list[dict[str, Any]]:
    """Eventos futuros de vencimento, do mais distante ao dia do limite."""
    eventos: list[dict[str, Any]] = []
    for marco in MARCOS_DIAS:
        disparar_em = limite_contestar - timedelta(days=marco)
        if disparar_em < referencia:
            continue
        eventos.append(
            {
                "evento": "med.prazo.vencendo" if marco else "med.prazo.ultimo_dia",
                "versao": "1",
                "idempotencia": _chave_idempotencia(data_transacao, tipo, valor_centavos, marco),
                "disparar_em": disparar_em.isoformat(),
                "dias_para_o_limite": marco,
                "data_transacao": data_transacao.isoformat(),
                "limite_contestar_ate": limite_contestar.isoformat(),
                "tipo_golpe": tipo,
                "valor_centavos": valor_centavos,
                "acao": (
                    "Contestar hoje no aplicativo do banco (MED): é o último dia do prazo."
                    if marco == 0
                    else f"Faltam {marco} dia(s) para o limite de contestação do MED; "
                    "conteste o quanto antes para preservar saldo bloqueável."
                ),
            }
        )
    return eventos


def serializar(payload: dict[str, Any]) -> bytes:
    return json.dumps(payload, ensure_ascii=False, sort_keys=True, separators=(",", ":")).encode(
        "utf-8"
    )


def assinar(payload: dict[str, Any], segredo: str, timestamp: int) -> str:
    """Cabeçalho ``t=<unix>,v1=<hmac-sha256 hex>`` sobre ``t.payload``."""
    corpo = serializar(payload)
    mac = hmac.new(
        segredo.encode("utf-8"), f"{timestamp}.".encode() + corpo, hashlib.sha256
    ).hexdigest()
    return f"t={timestamp},v1={mac}"


def validar_assinatura(
    corpo: bytes,
    cabecalho: str,
    segredo: str,
    agora: int,
    tolerancia: int = TOLERANCIA_REPLAY_SEGUNDOS,
) -> bool:
    """Valida HMAC + tolerância de tempo (anti-replay), em tempo constante."""
    if not segredo or not cabecalho or len(cabecalho) > 200:
        return False
    partes: dict[str, str] = {}
    for pedaco in cabecalho.split(","):
        if "=" not in pedaco:
            return False
        chave, valor = pedaco.split("=", 1)
        partes[chave.strip()] = valor.strip()
    try:
        timestamp = int(partes.get("t", ""))
    except ValueError:
        return False
    recebido = partes.get("v1", "")
    if not recebido or abs(agora - timestamp) > tolerancia:
        return False
    esperado = hmac.new(
        segredo.encode("utf-8"), f"{timestamp}.".encode() + corpo, hashlib.sha256
    ).hexdigest()
    return hmac.compare_digest(recebido, esperado)
