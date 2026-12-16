"""API HTTP: endpoints, OpenAPI, chave, rate limit, headers, webhook."""

import pytest
from fastapi.testclient import TestClient

from med_prazo_api.app import RateLimit, create_app
from med_prazo_api.config import Config

PEDIDO = {
    "data_transacao": "2026-12-10",
    "valor_centavos": 250000,
    "tipo": "falso-advogado",
    "data_referencia": "2026-12-16",
}


@pytest.fixture()
def cliente():
    return TestClient(create_app(Config()))


def test_health_e_raiz(cliente):
    assert cliente.get("/health").json()["status"] == "ok"
    raiz = cliente.get("/").json()
    assert raiz["nome"] == "med-prazo-api" and raiz["versao_dados"]


def test_prazos_get(cliente):
    r = cliente.get("/v1/prazos", params=PEDIDO)
    assert r.status_code == 200
    corpo = r.json()
    assert corpo["prazos"]["limite_contestar_ate"] == "2027-02-28"
    assert corpo["checklist_documentos"] and corpo["modelo_descricao_contestacao"]


def test_prazos_post(cliente):
    r = cliente.post("/v1/prazos", json=PEDIDO)
    assert r.status_code == 200
    assert r.json()["transacao"]["valor_formatado"] == "R$ 2.500,00"


def test_tipos_e_um_tipo(cliente):
    tipos = cliente.get("/v1/tipos-golpe").json()["tipos_golpe"]
    assert len(tipos) == 8
    um = cliente.get("/v1/tipos-golpe/loja-falsa").json()
    assert um["checklist_documentos"]
    assert cliente.get("/v1/tipos-golpe/nao-existe").status_code == 404


def test_regras_e_metodologia(cliente):
    regras = cliente.get("/v1/regras").json()["regras"]
    assert all(r["fonte"] and r["data_fonte"] for r in regras)
    meta = cliente.get("/v1/metodologia").json()
    assert meta["como_calcula"] and "persistência" in meta["privacidade"]


def test_openapi(cliente):
    spec = cliente.get("/openapi.json").json()
    for rota in ("/v1/prazos", "/v1/tipos-golpe", "/v1/webhook/vencimento"):
        assert rota in spec["paths"]


def test_headers_seguranca(cliente):
    r = cliente.get("/health")
    assert r.headers["x-content-type-options"] == "nosniff"
    assert r.headers["x-frame-options"] == "DENY"
    assert "default-src 'none'" in r.headers["content-security-policy"]


def test_chave_exigida_quando_configurada():
    cliente = TestClient(create_app(Config(api_key="segredo-de-teste")))
    assert cliente.get("/v1/prazos", params=PEDIDO).status_code == 401
    ok = cliente.get("/v1/prazos", params=PEDIDO, headers={"X-API-Key": "segredo-de-teste"})
    assert ok.status_code == 200


def test_prod_sem_chave_nao_sobe(monkeypatch):
    monkeypatch.setenv("MED_ENV", "prod")
    monkeypatch.delenv("MED_API_KEY", raising=False)
    with pytest.raises(RuntimeError):
        Config.do_ambiente()


def test_rate_limit_429():
    cliente = TestClient(create_app(Config(rate_limit_por_minuto=2)))
    assert cliente.get("/v1/regras").status_code == 200
    assert cliente.get("/v1/regras").status_code == 200
    assert cliente.get("/v1/regras").status_code == 429


def test_corpo_grande_413():
    cliente = TestClient(create_app(Config(max_body_bytes=1024)))
    r = cliente.post(
        "/v1/prazos", content=b"x" * 5000, headers={"content-type": "application/json"}
    )
    assert r.status_code == 413


def test_webhook_gerar_e_validar():
    segredo = "teste-" + "webhook"
    cliente = TestClient(create_app(Config(webhook_secret=segredo)))
    r = cliente.post("/v1/webhook/vencimento", json=PEDIDO)
    assert r.status_code == 200
    corpo = r.json()
    assert corpo["assinado"] is True and len(corpo["eventos"]) == 4
    primeiro = corpo["eventos"][0]
    ok = cliente.post(
        "/v1/webhook/validar",
        json={
            "corpo": primeiro["corpo_canonico"],
            "assinatura": primeiro["cabecalho_x_med_assinatura"],
        },
    )
    assert ok.json()["valido"] is True
    adulterado = cliente.post(
        "/v1/webhook/validar",
        json={
            "corpo": primeiro["corpo_canonico"] + " ",
            "assinatura": primeiro["cabecalho_x_med_assinatura"],
        },
    )
    assert adulterado.json()["valido"] is False


def test_webhook_sem_segredo_declara(cliente):
    r = cliente.post("/v1/webhook/vencimento", json=PEDIDO)
    assert r.json()["assinado"] is False
    assert (
        cliente.post(
            "/v1/webhook/validar", json={"corpo": "{}", "assinatura": "t=1,v1=x"}
        ).status_code
        == 503
    )


def test_docs_desligados_por_padrao_em_prod(monkeypatch):
    monkeypatch.setenv("MED_ENV", "prod")
    monkeypatch.setenv("MED_API_KEY", "chave-de-teste")
    monkeypatch.delenv("MED_DOCS", raising=False)
    cfg = Config.do_ambiente()
    assert cfg.docs is False
    cliente = TestClient(create_app(cfg))
    assert cliente.get("/docs").status_code == 404
    assert cliente.get("/openapi.json").status_code == 404
    assert "GET /openapi.json" not in cliente.get("/").json()["endpoints"]


def test_docs_ligados_com_flag_explicita_em_prod(monkeypatch):
    monkeypatch.setenv("MED_ENV", "prod")
    monkeypatch.setenv("MED_API_KEY", "chave-de-teste")
    monkeypatch.setenv("MED_DOCS", "true")
    assert Config.do_ambiente().docs is True


def test_docs_ligados_por_padrao_fora_de_prod(monkeypatch):
    monkeypatch.setenv("MED_ENV", "dev")
    monkeypatch.delenv("MED_DOCS", raising=False)
    assert Config.do_ambiente().docs is True
    monkeypatch.setenv("MED_DOCS", "false")
    assert Config.do_ambiente().docs is False


def test_rate_limit_teto_de_baldes():
    limite = RateLimit(por_minuto=120, max_baldes=50)
    for i in range(500):
        assert limite.permitir(f"203.0.113.{i}") is True
    assert len(limite._baldes) <= 50


def test_rate_limit_expira_e_remove_balde():
    limite = RateLimit(por_minuto=1, max_baldes=2)
    assert limite.permitir("a") is True
    assert limite.permitir("a") is False
    # envelhece as marcas para além da janela de 60 s
    for balde in limite._baldes.values():
        for j in range(len(balde)):
            balde[j] -= 61
    assert limite.permitir("b") is True
    assert limite.permitir("c") is True
    assert "a" not in limite._baldes
