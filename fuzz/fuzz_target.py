"""Fuzzing (A46): entrada arbitrária nunca quebra o motor de prazos do MED."""

import sys
from datetime import date, timedelta

import atheris

sys.path.insert(0, "src")

from med_prazo_api.core.med import EntradaInvalida, calcular_prazos  # noqa: E402

TIPOS = ["falso-advogado", "loja-falsa", "outro", "inexistente", "", "x" * 50]


def testar(dados: bytes) -> None:
    if len(dados) < 8:
        return
    tipo = TIPOS[dados[0] % len(TIPOS)]
    try:
        transacao = date(2020, 11, 16) + timedelta(days=int.from_bytes(dados[1:3], "big") % 4000)
        referencia = transacao + timedelta(days=int.from_bytes(dados[3:5], "big") % 200 - 10)
        resultado = calcular_prazos(
            data_transacao=transacao,
            valor_centavos=int.from_bytes(dados[5:8], "big") % 200_000_000_000,
            tipo=tipo,
            data_referencia=referencia,
        )
    except EntradaInvalida:
        return
    assert resultado["prazos"]["limite_contestar_ate"] > transacao.isoformat()
    assert resultado["checklist_documentos"]


if __name__ == "__main__":
    atheris.Setup(sys.argv, testar)
    atheris.Fuzz()
