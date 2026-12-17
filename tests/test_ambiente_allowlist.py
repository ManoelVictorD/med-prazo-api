"""Parecer ESP-11 17/12: apelido de produção não fura o fail-closed."""

import pytest

from med_prazo_api.config import Config


@pytest.mark.parametrize(
    "apelido",
    ["prod", "production", "PRODUCTION", "producao", "produção", "prd", "live", " Production "],
)
def test_apelido_producao_sem_chave_nao_sobe(monkeypatch, apelido):
    monkeypatch.setenv("MED_ENV", apelido)
    monkeypatch.delenv("MED_API_KEY", raising=False)
    monkeypatch.delenv("MED_DOCS", raising=False)
    with pytest.raises(RuntimeError):
        Config.do_ambiente()


@pytest.mark.parametrize("apelido", ["production", "produção", "prd"])
def test_apelido_producao_com_chave_docs_desligados(monkeypatch, apelido):
    monkeypatch.setenv("MED_ENV", apelido)
    monkeypatch.setenv("MED_API_KEY", "chave-de-teste")
    monkeypatch.delenv("MED_DOCS", raising=False)
    cfg = Config.do_ambiente()
    assert cfg.ambiente == "prod"
    assert cfg.docs is False


@pytest.mark.parametrize("desconhecido", ["producao2", "prodution", "", "qualquer"])
def test_ambiente_desconhecido_nao_sobe(monkeypatch, desconhecido):
    monkeypatch.setenv("MED_ENV", desconhecido)
    monkeypatch.setenv("MED_API_KEY", "chave-de-teste")
    with pytest.raises(RuntimeError):
        Config.do_ambiente()


@pytest.mark.parametrize("dev", ["dev", "development", "test", "local"])
def test_dev_continua_subindo_sem_chave(monkeypatch, dev):
    monkeypatch.setenv("MED_ENV", dev)
    monkeypatch.delenv("MED_API_KEY", raising=False)
    monkeypatch.delenv("MED_DOCS", raising=False)
    assert Config.do_ambiente().docs is True
