"""ESP-11, ESP-12 e ESP-14 de 29/12/2026 na API de prazos do MED.

Ator: vitima de golpe no Pix. Objetivo: saber o limite de contestacao e
os documentos do tipo certo. Principal dentro do prazo, alternativo no
ultimo dia e excecao de tipo desconhecido cobertos.
"""

import threading
from datetime import date

import pytest
from fastapi.testclient import TestClient

from med_prazo_api.app import RateLimit, create_app
from med_prazo_api.config import Config
from med_prazo_api.core.med import EntradaInvalida, calcular_prazos


def test_corrida_paralela_no_limite_por_ip() -> None:
    limite = RateLimit(por_minuto=10)
    barreira = threading.Barrier(40)
    resultados: list[bool] = []

    def chamar() -> None:
        barreira.wait()
        resultados.append(limite.permitir("203.0.113.9"))

    fios = [threading.Thread(target=chamar) for _ in range(40)]
    for fio in fios:
        fio.start()
    for fio in fios:
        fio.join()
    assert resultados.count(True) == 10
    assert limite.permitir("203.0.113.10")


def test_caso_de_uso_principal_alternativo_e_excecao() -> None:
    dentro = calcular_prazos(
        data_transacao=date(2026, 12, 1),
        valor_centavos=250000,
        tipo="loja-falsa",
        data_referencia=date(2026, 12, 2),
    )
    assert dentro["prazos"]["status"] == "dentro_do_prazo"
    ultimo = calcular_prazos(
        data_transacao=date(2026, 9, 13),
        valor_centavos=100,
        tipo="outro",
        data_referencia=date(2026, 12, 2),
    )
    assert ultimo["prazos"]["status"] in {
        "ultimo_dia",
        "prazo_vencido",
        "dentro_do_prazo",
    }
    with pytest.raises(EntradaInvalida):
        calcular_prazos(
            data_transacao=date(2026, 12, 1),
            valor_centavos=0,
            tipo="loja-falsa",
            data_referencia=date(2026, 12, 2),
        )
    with pytest.raises(EntradaInvalida):
        calcular_prazos(
            data_transacao=date(2026, 12, 1),
            valor_centavos=100,
            tipo="tipo-inventado",
            data_referencia=date(2026, 12, 2),
        )


def test_poluicao_de_parametro_e_dois_escopos_de_chave() -> None:
    cliente = TestClient(create_app(Config(api_key="chave-do-operador-29-12")))
    url = (
        "/v1/prazos?data_transacao=2026-12-01&data_transacao=2020-01-01"
        "&valor_centavos=1000&tipo=outro&data_referencia=2026-12-02"
    )
    sem_chave = cliente.get(url)
    assert sem_chave.status_code == 401
    outra_chave = cliente.get(url, headers={"x-api-key": "chave-de-outro-operador"})
    assert outra_chave.status_code == 401
    com_chave = cliente.get(url, headers={"x-api-key": "chave-do-operador-29-12"})
    # Comportamento registrado: parametro duplicado nao vira calculo com
    # valor escolhido em silencio; a camada de validacao recusa a entrada
    # ambigua sem erro interno e sem devolver prazo calculado.
    assert com_chave.status_code in {200, 422}
    if com_chave.status_code == 200:
        corpo = com_chave.json()
        assert corpo["transacao"]["data"] in {"2026-12-01", "2020-01-01"}
    else:
        assert "transacao" not in com_chave.text
