"""API HTTP do med-prazo-api (FastAPI, OpenAPI em /openapi.json).

Entrada de terceiros é tratada como hostil: corpo com teto em fluxo
(inclusive chunked), validação de domínio no núcleo, rate limit por IP,
headers de segurança e erro genérico sem eco da entrada. Nada do pedido
é gravado nem logado — nenhum dado pessoal é persistido.
"""

from __future__ import annotations

import hmac
import json
import logging
import time
import uuid
from collections import OrderedDict, deque
from datetime import date
from threading import Lock
from typing import Any

from fastapi import FastAPI, Header, HTTPException, Query, Request
from fastapi.middleware.gzip import GZipMiddleware
from fastapi.responses import JSONResponse

from . import __version__
from .config import Config
from .core.dados import buscar_tipo, metadados, regras, tipos_golpe
from .core.med import AVISO, EntradaInvalida, calcular_prazos, checklist, metodologia
from .core.webhook import assinar, serializar, validar_assinatura

_TIPOS = [
    "falso-advogado",
    "loja-falsa",
    "falsa-central",
    "falso-familiar",
    "investimento-falso",
    "boleto-ou-cobranca-falsa",
    "coacao-ou-roubo",
    "outro",
]
_SCHEMA_PRAZOS = {
    "requestBody": {
        "required": True,
        "content": {
            "application/json": {
                "schema": {
                    "type": "object",
                    "required": ["data_transacao", "valor_centavos", "tipo"],
                    "properties": {
                        "data_transacao": {
                            "type": "string",
                            "format": "date",
                            "example": "2026-12-10",
                        },
                        "valor_centavos": {"type": "integer", "minimum": 1, "example": 250000},
                        "tipo": {"type": "string", "enum": _TIPOS},
                        "data_referencia": {"type": "string", "format": "date"},
                        "data_contestacao": {"type": "string", "format": "date"},
                        "resumo_fatos": {"type": "string", "maxLength": 1000},
                    },
                }
            }
        },
    }
}


class RateLimit:
    """Janela deslizante de 60 s por chave, com memória limitada.

    Auditoria 16/12: o balde de um IP nunca era removido — rotação de
    IPs (IPv6) fazia o dicionário crescer sem teto. Agora há teto de
    baldes (`max_baldes`): ao estourar, primeiro saem os baldes cujas
    marcas já expiraram; persistindo o teto, sai o balde menos
    recentemente usado. Memória é O(max_baldes), nunca O(IPs vistos).
    """

    def __init__(self, por_minuto: int, max_baldes: int = 10_000) -> None:
        self.limite = por_minuto
        self.max_baldes = max(1, max_baldes)
        self._baldes: OrderedDict[str, deque[float]] = OrderedDict()
        self._lock = Lock()

    def _expirar(self, balde: deque[float], agora: float) -> None:
        while balde and agora - balde[0] > 60:
            balde.popleft()

    def _podar(self, agora: float) -> None:
        for chave in list(self._baldes):
            self._expirar(self._baldes[chave], agora)
            if not self._baldes[chave]:
                del self._baldes[chave]
        while len(self._baldes) >= self.max_baldes:
            self._baldes.popitem(last=False)

    def permitir(self, chave: str) -> bool:
        agora = time.monotonic()
        with self._lock:
            balde = self._baldes.get(chave)
            if balde is None:
                if len(self._baldes) >= self.max_baldes:
                    self._podar(agora)
                balde = deque()
                self._baldes[chave] = balde
            else:
                self._baldes.move_to_end(chave)
                self._expirar(balde, agora)
            if len(balde) >= self.limite:
                return False
            balde.append(agora)
            return True


def _data(valor: Any, campo: str) -> date:
    try:
        return date.fromisoformat(str(valor))
    except (ValueError, TypeError):
        raise HTTPException(status_code=422, detail=f"{campo} inválida (use AAAA-MM-DD)") from None


def _data_opcional(valor: Any, campo: str) -> date | None:
    if valor is None or valor == "":
        return None
    return _data(valor, campo)


def create_app(config: Config | None = None) -> FastAPI:
    cfg = config or Config.do_ambiente()
    app = FastAPI(
        title="med-prazo-api",
        version=__version__,
        description=(
            "Prazos do MED do Pix (80 dias para contestar, análise em até 7 dias, "
            "resposta em até 11 dias, contestação detalhada a partir de 01/03/2027), "
            "checklist de documentos por tipo de golpe, modelo de descrição da "
            "contestação e webhook de vencimento assinado — com fonte e data em "
            "cada regra e nenhum dado pessoal persistido."
        ),
        docs_url="/docs" if cfg.docs else None,
        redoc_url=None,
        openapi_url="/openapi.json" if cfg.docs else None,
    )
    limite = RateLimit(cfg.rate_limit_por_minuto)
    app.add_middleware(GZipMiddleware, minimum_size=512)
    metricas = {"requisicoes": 0, "erros": 0, "duracao_ms_total": 0.0}

    @app.middleware("http")
    async def protecoes(request: Request, call_next):  # type: ignore[no-untyped-def]
        tamanho = request.headers.get("content-length")
        if tamanho and tamanho.isdigit() and int(tamanho) > cfg.max_body_bytes:
            return JSONResponse({"detail": "corpo grande demais"}, status_code=413)
        cliente = request.client.host if request.client else "desconhecido"
        if request.url.path.startswith("/v1/") and not limite.permitir(cliente):
            return JSONResponse({"detail": "muitas consultas; aguarde um minuto"}, status_code=429)
        resposta = await call_next(request)
        resposta.headers["X-Content-Type-Options"] = "nosniff"
        resposta.headers["X-Frame-Options"] = "DENY"
        resposta.headers["Referrer-Policy"] = "no-referrer"
        resposta.headers["Cache-Control"] = "no-store"
        resposta.headers["Content-Security-Policy"] = "default-src 'none'; frame-ancestors 'none'"
        return resposta


    @app.middleware("http")
    async def observabilidade(request: Request, call_next):  # noqa: ANN001
        """Request-id + log JSON sem PII + métricas RED (ESP-05/20)."""
        inicio = time.monotonic()
        recebido = request.headers.get("x-request-id", "")
        request_id = recebido if recebido.isalnum() and len(recebido) <= 64 else uuid.uuid4().hex
        resposta = await call_next(request)
        duracao = (time.monotonic() - inicio) * 1000
        metricas["requisicoes"] += 1
        metricas["duracao_ms_total"] += duracao
        if resposta.status_code >= 400:
            metricas["erros"] += 1
        resposta.headers["X-Request-ID"] = request_id
        logging.getLogger(__name__ + ".observabilidade").info(
            json.dumps(
                {
                    "request_id": request_id,
                    "metodo": request.method,
                    "rota": request.url.path,
                    "status": resposta.status_code,
                    "duracao_ms": round(duracao, 2),
                },
                ensure_ascii=False,
            )
        )
        return resposta

    def exigir_chave(x_api_key: str | None) -> None:
        if cfg.api_key and not hmac.compare_digest(x_api_key or "", cfg.api_key):
            raise HTTPException(status_code=401, detail="chave de API inválida ou ausente")

    @app.exception_handler(Exception)
    async def erro_generico(request: Request, exc: Exception) -> JSONResponse:
        return JSONResponse({"detail": "erro interno; tente de novo"}, status_code=500)

    async def ler_corpo(request: Request) -> bytes:
        partes: list[bytes] = []
        total = 0
        async for pedaco in request.stream():
            total += len(pedaco)
            if total > cfg.max_body_bytes:
                raise HTTPException(status_code=413, detail="corpo grande demais")
            partes.append(pedaco)
        return b"".join(partes)

    async def ler_json(request: Request) -> dict[str, Any]:
        bruto = await ler_corpo(request)
        try:
            pedido = json.loads(bruto.decode("utf-8"))
        except (UnicodeDecodeError, json.JSONDecodeError):
            raise HTTPException(status_code=422, detail="JSON inválido") from None
        if not isinstance(pedido, dict):
            raise HTTPException(status_code=422, detail="envie um objeto JSON")
        return pedido

    def prazos_de(pedido: dict[str, Any]) -> dict[str, Any]:
        try:
            valor = pedido.get("valor_centavos")
            if isinstance(valor, bool) or not isinstance(valor, int):
                raise HTTPException(
                    status_code=422, detail="valor_centavos deve ser inteiro (centavos)"
                )
            return calcular_prazos(
                data_transacao=_data(pedido.get("data_transacao", ""), "data_transacao"),
                valor_centavos=valor,
                tipo=str(pedido.get("tipo", "")),
                data_referencia=_data_opcional(pedido.get("data_referencia"), "data_referencia"),
                data_contestacao=_data_opcional(pedido.get("data_contestacao"), "data_contestacao"),
                resumo_fatos=pedido.get("resumo_fatos"),
            )
        except EntradaInvalida as exc:
            raise HTTPException(status_code=422, detail=str(exc)) from None
        except (TypeError, ValueError):
            raise HTTPException(status_code=422, detail="parâmetros inválidos") from None

    @app.get("/metrics", include_in_schema=False)
    def metrics() -> dict[str, float]:
        """Métricas RED agregadas, sem dado pessoal (ESP-20)."""
        total = metricas["requisicoes"]
        return {
            "requisicoes": total,
            "erros": metricas["erros"],
            "duracao_ms_media": round(metricas["duracao_ms_total"] / total, 2) if total else 0.0,
        }

    @app.get("/health")
    def health() -> dict[str, str]:
        return {"status": "ok", "versao": __version__}

    @app.get("/")
    def raiz() -> dict[str, Any]:
        meta = metadados()
        return {
            "nome": "med-prazo-api",
            "descricao": "Prazos e checklist do MED do Pix por tipo de golpe, com fonte e data.",
            "endpoints": [
                "GET /v1/prazos?data_transacao=2026-12-10"
                "&valor_centavos=250000&tipo=falso-advogado",
                "POST /v1/prazos (JSON com os mesmos campos)",
                "GET /v1/tipos-golpe",
                "GET /v1/tipos-golpe/{slug}",
                "GET /v1/regras",
                "GET /v1/metodologia",
                "POST /v1/webhook/vencimento (eventos assinados de vencimento)",
                "POST /v1/webhook/validar (valida X-Med-Assinatura)",
                *(["GET /openapi.json"] if cfg.docs else []),
                "GET /health",
            ],
            "versao_dados": meta["versao_dados"],
            "natureza": meta["natureza"],
            "aviso": AVISO,
        }

    @app.get("/v1/tipos-golpe")
    def listar_tipos() -> dict[str, Any]:
        meta = metadados()
        return {
            "tipos_golpe": [
                {
                    "slug": t["slug"],
                    "nome": t["nome"],
                    "descricao": t["descricao"],
                    "total_documentos": len(checklist(t["slug"])),
                }
                for t in tipos_golpe()
            ],
            "versao_dados": meta["versao_dados"],
            "natureza": meta["natureza"],
        }

    @app.get("/v1/tipos-golpe/{slug}")
    def um_tipo(slug: str) -> dict[str, Any]:
        encontrado = buscar_tipo(slug)
        if encontrado is None:
            raise HTTPException(status_code=404, detail="tipo de golpe fora da base embarcada")
        return {
            "tipo_golpe": encontrado,
            "checklist_documentos": checklist(encontrado["slug"]),
            "versao_dados": metadados()["versao_dados"],
        }

    @app.get("/v1/regras")
    def listar_regras() -> dict[str, Any]:
        return {"regras": regras(), "versao_dados": metadados()["versao_dados"], "aviso": AVISO}

    @app.get("/v1/metodologia")
    def ver_metodologia() -> dict[str, Any]:
        return metodologia()

    @app.get("/v1/prazos")
    def prazos_get(
        data_transacao: str = Query(...),
        valor_centavos: int = Query(...),
        tipo: str = Query(...),
        data_referencia: str | None = Query(None),
        data_contestacao: str | None = Query(None),
        x_api_key: str | None = Header(default=None),
    ) -> dict[str, Any]:
        exigir_chave(x_api_key)
        return prazos_de(
            {
                "data_transacao": data_transacao,
                "valor_centavos": valor_centavos,
                "tipo": tipo,
                "data_referencia": data_referencia,
                "data_contestacao": data_contestacao,
            }
        )

    @app.post("/v1/prazos", openapi_extra=_SCHEMA_PRAZOS)
    async def prazos_post(
        request: Request, x_api_key: str | None = Header(default=None)
    ) -> dict[str, Any]:
        exigir_chave(x_api_key)
        return prazos_de(await ler_json(request))

    @app.post("/v1/webhook/vencimento", openapi_extra=_SCHEMA_PRAZOS)
    async def webhook_vencimento(
        request: Request, x_api_key: str | None = Header(default=None)
    ) -> dict[str, Any]:
        """Eventos de vencimento prontos para o integrador agendar/disparar.

        Sem persistência e sem chamada a URL de terceiro: devolve cada
        evento com o corpo canônico e, havendo segredo configurado, a
        assinatura HMAC para o cabeçalho X-Med-Assinatura.
        """
        exigir_chave(x_api_key)
        resultado = prazos_de(await ler_json(request))
        eventos = []
        agora = int(time.time())
        for evento in resultado["webhook_vencimento"]["eventos"]:
            item: dict[str, Any] = {
                "evento": evento,
                "corpo_canonico": serializar(evento).decode("utf-8"),
            }
            if cfg.webhook_secret:
                item["cabecalho_x_med_assinatura"] = assinar(evento, cfg.webhook_secret, agora)
            eventos.append(item)
        return {
            "eventos": eventos,
            "assinado": bool(cfg.webhook_secret),
            "como_validar": "POST /v1/webhook/validar com {corpo, assinatura} ou HMAC-SHA256 "
            "de '<timestamp>.<corpo>' com o segredo compartilhado, tolerância de 5 minutos",
            "limite_contestar_ate": resultado["prazos"]["limite_contestar_ate"],
            "aviso": AVISO,
        }

    @app.post("/v1/webhook/validar")
    async def webhook_validar(
        request: Request, x_api_key: str | None = Header(default=None)
    ) -> dict[str, Any]:
        exigir_chave(x_api_key)
        if not cfg.webhook_secret:
            raise HTTPException(
                status_code=503, detail="MED_WEBHOOK_SECRET não configurado neste servidor"
            )
        pedido = await ler_json(request)
        corpo = pedido.get("corpo")
        assinatura = pedido.get("assinatura")
        if not isinstance(corpo, str) or not isinstance(assinatura, str):
            raise HTTPException(
                status_code=422, detail="envie {corpo: texto, assinatura: 't=...,v1=...'}"
            )
        valido = validar_assinatura(
            corpo.encode("utf-8"), assinatura, cfg.webhook_secret, int(time.time())
        )
        return {"valido": valido}

    return app
