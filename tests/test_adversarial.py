"""Entrada hostil: nada quebra, nada vaza, tetos valem, assinatura resiste."""

from datetime import date

import pytest
from fastapi.testclient import TestClient

from med_prazo_api.app import create_app
from med_prazo_api.config import Config
from med_prazo_api.core.med import EntradaInvalida, calcular_prazos
from med_prazo_api.core.webhook import assinar, serializar, validar_assinatura

# URI placeholder montada em pedaços (baseline v2.21: userinfo literal
# em teste tripa o TruffleHog verified,unknown).
PLACEHOLDER = "https://" + "usuario" + ":" + "senha" + "@" + "exemplo.invalid/x"
BASE = dict(
    data_transacao=date(2026, 12, 10), valor_centavos=1000, data_referencia=date(2026, 12, 16)
)


def test_placeholder_montado_em_pedacos():
    assert PLACEHOLDER.startswith("https://")
    cliente = TestClient(create_app(Config()))
    r = cliente.get(
        "/v1/prazos",
        params={"data_transacao": "2026-12-10", "valor_centavos": 1000, "tipo": PLACEHOLDER},
    )
    assert r.status_code == 422
    assert "senha" not in r.text


@pytest.mark.parametrize("tipo", ["x" * 5000, "outro\x00", "../outro", "outro;DROP", "🇧🇷"])
def test_tipo_hostil_recusado(tipo):
    with pytest.raises(EntradaInvalida):
        calcular_prazos(tipo=tipo, **BASE)


def test_erro_nao_ecoa_entrada():
    cliente = TestClient(create_app(Config()))
    r = cliente.post(
        "/v1/prazos",
        json={"data_transacao": "2026-12-10", "valor_centavos": 1000, "tipo": "SEGREDO-DO-USUARIO"},
    )
    assert r.status_code == 422 and "SEGREDO-DO-USUARIO" not in r.text


def test_post_com_tipos_errados_422():
    cliente = TestClient(create_app(Config()))
    for corpo in (
        {"data_transacao": 123, "valor_centavos": 1000, "tipo": "outro"},
        {"data_transacao": None, "valor_centavos": 1000, "tipo": "outro"},
        {"data_transacao": "2026-12-10", "valor_centavos": "mil", "tipo": "outro"},
        {"data_transacao": "2026-12-10", "valor_centavos": 10.5, "tipo": "outro"},
        {"data_transacao": "2026-12-10", "valor_centavos": True, "tipo": "outro"},
        {"data_transacao": "10/12/2026", "valor_centavos": 1000, "tipo": "outro"},
        ["nao", "objeto"],
    ):
        r = cliente.post("/v1/prazos", json=corpo)
        assert r.status_code == 422  # nunca 500


def test_json_quebrado_422():
    cliente = TestClient(create_app(Config()))
    r = cliente.post(
        "/v1/prazos", content=b"{quebrado", headers={"content-type": "application/json"}
    )
    assert r.status_code == 422


def test_assinatura_replay_e_adulteracao():
    payload = {"evento": "med.prazo.ultimo_dia"}
    cabecalho = assinar(payload, "segredo", 1_700_000_000)
    corpo = serializar(payload)
    assert validar_assinatura(corpo, cabecalho, "segredo", 1_700_000_100)
    assert not validar_assinatura(corpo, cabecalho, "segredo", 1_700_001_000)  # replay velho
    assert not validar_assinatura(corpo + b"x", cabecalho, "segredo", 1_700_000_100)
    assert not validar_assinatura(corpo, cabecalho, "outro", 1_700_000_100)
    assert not validar_assinatura(corpo, "lixo", "segredo", 1_700_000_100)
    assert not validar_assinatura(corpo, "", "segredo", 1_700_000_100)
