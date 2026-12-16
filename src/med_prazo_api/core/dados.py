"""Dados embarcados, versionados e editáveis (``data/regras-med.json``).

Regras do MED com fonte e data; checklist por tipo de golpe. Editar o
JSON muda prazos/checklist sem tocar no código — a versão dos dados vai
em toda resposta para quem consome saber o que foi usado.
"""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

_CACHE: dict[str, Any] | None = None


def _caminho_dados() -> Path:
    explicito = os.environ.get("MED_DADOS", "").strip()
    if explicito:
        return Path(explicito)
    # src/med_prazo_api/core/dados.py -> raiz do repo / data
    return Path(__file__).resolve().parents[3] / "data" / "regras-med.json"


def carregar_dados() -> dict[str, Any]:
    """Lê e valida minimamente o arquivo de dados (cache em memória)."""
    global _CACHE
    if _CACHE is None:
        bruto = json.loads(_caminho_dados().read_text(encoding="utf-8"))
        if not isinstance(bruto, dict) or not isinstance(bruto.get("tipos_golpe"), list):
            raise ValueError("data/regras-med.json inválido: falta a lista 'tipos_golpe'")
        if not isinstance(bruto.get("regras"), list) or not bruto["regras"]:
            raise ValueError("data/regras-med.json inválido: falta a lista 'regras'")
        vistos: set[str] = set()
        for item in bruto["tipos_golpe"]:
            slug = str(item.get("slug", ""))
            if not slug or slug in vistos or not isinstance(item.get("checklist"), list):
                raise ValueError(f"tipo de golpe inválido ou duplicado: {slug!r}")
            vistos.add(slug)
        for regra in bruto["regras"]:
            if not regra.get("fonte") or not regra.get("data_fonte"):
                raise ValueError(f"regra sem fonte/data: {regra.get('id')!r}")
        _CACHE = bruto
    return _CACHE


def tipos_golpe() -> list[dict[str, Any]]:
    return list(carregar_dados()["tipos_golpe"])


def buscar_tipo(slug: str) -> dict[str, Any] | None:
    codigo = (slug or "").strip().lower()
    for item in tipos_golpe():
        if item["slug"] == codigo:
            return item
    return None


def regras() -> list[dict[str, Any]]:
    return list(carregar_dados()["regras"])


def regra(regra_id: str) -> dict[str, Any]:
    for item in regras():
        if item["id"] == regra_id:
            return item
    raise ValueError(f"regra ausente nos dados: {regra_id}")


def documentos_base() -> list[dict[str, Any]]:
    return list(carregar_dados().get("documentos_base", []))


def metadados() -> dict[str, Any]:
    dados = carregar_dados()
    return {
        "versao_dados": dados.get("versao_dados"),
        "atualizado_em": dados.get("atualizado_em"),
        "natureza": dados.get("natureza"),
        "fonte_dor": dados.get("fonte_dor"),
        "metodologia_resumo": dados.get("metodologia_resumo"),
        "total_tipos_golpe": len(tipos_golpe()),
        "total_regras": len(regras()),
    }
