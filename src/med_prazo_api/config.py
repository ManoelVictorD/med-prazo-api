"""Configuração por variável de ambiente (segredo nunca no código)."""

from __future__ import annotations

import os
from dataclasses import dataclass


def _inteiro(nome: str, padrao: int, minimo: int, maximo: int) -> int:
    bruto = os.environ.get(nome, "").strip()
    if not bruto:
        return padrao
    try:
        valor = int(bruto)
    except ValueError:
        return padrao
    return max(minimo, min(maximo, valor))


# Allowlist de ambientes (parecer ESP-11 17/12): apelido de produção nunca
# pode cair no caminho "dev" por não ser o literal "prod" — MED_ENV=production
# subia sem chave e com /docs. Valor fora da allowlist não sobe (fail-closed).
AMBIENTES_PRODUCAO = frozenset({"prod", "production", "producao", "produção", "prd", "live"})
AMBIENTES_DEV = frozenset(
    {
        "dev",
        "development",
        "desenvolvimento",
        "test",
        "teste",
        "local",
        "staging",
        "homologacao",
        "homologação",
    }
)


def _normalizar_ambiente(bruto: str) -> str:
    ambiente = bruto.strip().lower()
    if ambiente in AMBIENTES_PRODUCAO:
        return "prod"
    if ambiente in AMBIENTES_DEV:
        return ambiente
    raise RuntimeError(
        f"MED_ENV={bruto!r} fora da allowlist {sorted(AMBIENTES_PRODUCAO | AMBIENTES_DEV)} "
        "(fail-closed: ambiente desconhecido não sobe)."
    )


def _docs(ambiente: str) -> bool:
    """MED_DOCS explícito manda; sem a flag, /docs e OpenAPI nascem
    desligados em produção e ligados fora dela (auditoria 16/12)."""
    bruto = os.environ.get("MED_DOCS")
    if bruto is not None:
        return bruto.strip().lower() == "true"
    return ambiente != "prod"


@dataclass(frozen=True)
class Config:
    ambiente: str = "dev"
    api_key: str = ""
    webhook_secret: str = ""
    rate_limit_por_minuto: int = 120
    max_body_bytes: int = 65_536
    docs: bool = True

    @classmethod
    def do_ambiente(cls) -> Config:
        ambiente = _normalizar_ambiente(os.environ.get("MED_ENV", "dev"))
        api_key = os.environ.get("MED_API_KEY", "").strip()
        if ambiente == "prod" and not api_key:
            raise RuntimeError(
                "MED_ENV de produção exige MED_API_KEY "
                "(fail-closed: API pública sem chave não sobe)."
            )
        return cls(
            ambiente=ambiente,
            api_key=api_key,
            webhook_secret=os.environ.get("MED_WEBHOOK_SECRET", "").strip(),
            rate_limit_por_minuto=_inteiro("MED_RATE_LIMIT_PER_MINUTE", 120, 1, 10_000),
            max_body_bytes=_inteiro("MED_MAX_BODY_BYTES", 65_536, 1_024, 1_048_576),
            docs=_docs(ambiente),
        )
