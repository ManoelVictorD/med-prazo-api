"""Motor: prazos 80/7/11, urgência, checklist, modelo e fontes."""

from datetime import date, timedelta

import pytest

from med_prazo_api.core.dados import metadados, regras, tipos_golpe
from med_prazo_api.core.med import EntradaInvalida, calcular_prazos, checklist, formatar_brl

BASE = dict(data_transacao=date(2026, 12, 10), valor_centavos=250000, tipo="falso-advogado")


def test_limite_80_dias():
    r = calcular_prazos(**BASE, data_referencia=date(2026, 12, 16))
    assert r["prazos"]["limite_contestar_ate"] == "2027-02-28"
    assert r["prazos"]["dias_restantes"] == 74
    assert r["prazos"]["status"] == "dentro_do_prazo"
    assert r["prazos"]["urgencia"] == "normal"


def test_projecao_analise_7_e_resposta_11():
    r = calcular_prazos(**BASE, data_referencia=date(2026, 12, 16))
    assert r["prazos"]["analise_bancos_recebedores_ate"] == "2026-12-23"
    assert r["prazos"]["resposta_procedencia_ate"] == "2026-12-27"
    assert r["prazos"]["base_calculo_analise"].startswith("projecao")


def test_com_contestacao_real():
    r = calcular_prazos(
        **BASE, data_referencia=date(2026, 12, 20), data_contestacao=date(2026, 12, 12)
    )
    assert r["prazos"]["analise_bancos_recebedores_ate"] == "2026-12-19"
    assert r["prazos"]["resposta_procedencia_ate"] == "2026-12-23"
    assert r["prazos"]["contestacao_dentro_do_prazo"] is True
    assert "protocolo" in r["recomendacao"]


def test_contestacao_fora_do_prazo_sinalizada():
    r = calcular_prazos(**BASE, data_referencia=date(2027, 3, 5), data_contestacao=date(2027, 3, 1))
    assert r["prazos"]["contestacao_dentro_do_prazo"] is False


@pytest.mark.parametrize(
    "restantes,urgencia",
    [(0, "critica"), (7, "critica"), (8, "alta"), (30, "alta"), (31, "normal")],
)
def test_urgencia_por_dias_restantes(restantes, urgencia):
    limite = BASE["data_transacao"] + timedelta(days=80)
    r = calcular_prazos(**BASE, data_referencia=limite - timedelta(days=restantes))
    assert r["prazos"]["urgencia"] == urgencia


def test_ultimo_dia_e_vencido():
    limite = BASE["data_transacao"] + timedelta(days=80)
    assert calcular_prazos(**BASE, data_referencia=limite)["prazos"]["status"] == "ultimo_dia"
    vencido = calcular_prazos(**BASE, data_referencia=limite + timedelta(days=1))
    assert vencido["prazos"]["status"] == "prazo_vencido"
    assert "Procon" in vencido["recomendacao"]
    assert vencido["webhook_vencimento"]["eventos"] == []


def test_detalhada_antes_e_depois_de_2027_03_01():
    antes = calcular_prazos(**BASE, data_referencia=date(2026, 12, 16))
    assert antes["prazos"]["contestacao_detalhada"]["vigente"] is False
    assert antes["prazos"]["contestacao_detalhada"]["a_partir_de"] == "2027-03-01"
    depois = calcular_prazos(
        data_transacao=date(2027, 2, 20),
        valor_centavos=1000,
        tipo="outro",
        data_referencia=date(2027, 3, 1),
    )
    assert depois["prazos"]["contestacao_detalhada"]["vigente"] is True


@pytest.mark.parametrize("slug", [t["slug"] for t in tipos_golpe()])
def test_checklist_todos_os_tipos(slug):
    itens = checklist(slug)
    assert len(itens) >= 8
    assert any(i["obrigatorio"] for i in itens)
    assert len({i["item"] for i in itens}) == len(itens)  # sem duplicar
    assert all(i["porque"] for i in itens)


def test_checklist_tipo_especifico():
    itens = " ".join(i["item"] for i in checklist("falso-advogado")).lower()
    assert "custas" in itens
    itens = " ".join(i["item"] for i in checklist("loja-falsa")).lower()
    assert "anúncio" in itens


def test_modelo_com_valor_data_e_marcadores():
    r = calcular_prazos(**BASE, data_referencia=date(2026, 12, 16))
    modelo = r["modelo_descricao_contestacao"]
    assert "R$ 2.500,00" in modelo and "10/12/2026" in modelo
    assert "Falso advogado" in modelo and "[chave de destino]" in modelo


def test_modelo_com_resumo():
    r = calcular_prazos(
        **BASE, data_referencia=date(2026, 12, 16), resumo_fatos="Recebi WhatsApp pedindo custas."
    )
    assert "Recebi WhatsApp pedindo custas." in r["modelo_descricao_contestacao"]


def test_regras_com_fonte_e_data():
    for regra in regras():
        assert regra["fonte"] and regra["data_fonte"]
    r = calcular_prazos(**BASE, data_referencia=date(2026, 12, 16))
    assert len(r["regras_aplicadas"]) == 5
    assert r["versao_dados"] == metadados()["versao_dados"]


@pytest.mark.parametrize(
    "valor,esperado", [(1, "R$ 0,01"), (100, "R$ 1,00"), (123456789, "R$ 1.234.567,89")]
)
def test_formatar_brl(valor, esperado):
    assert formatar_brl(valor) == esperado


@pytest.mark.parametrize(
    "mudanca",
    [
        {"valor_centavos": 0},
        {"valor_centavos": -5},
        {"valor_centavos": True},
        {"valor_centavos": 10.5},
        {"valor_centavos": 10**15},
        {"tipo": "inexistente"},
        {"tipo": ""},
        {"data_transacao": date(2019, 1, 1)},
    ],
)
def test_entrada_invalida_recusada(mudanca):
    with pytest.raises(EntradaInvalida):
        calcular_prazos(**{**BASE, **mudanca}, data_referencia=date(2026, 12, 16))


def test_referencia_anterior_a_transacao():
    with pytest.raises(EntradaInvalida):
        calcular_prazos(**BASE, data_referencia=date(2026, 12, 9))


def test_resumo_com_link_ou_longo_recusado():
    with pytest.raises(EntradaInvalida):
        calcular_prazos(
            **BASE, data_referencia=date(2026, 12, 16), resumo_fatos="veja https://exemplo.invalid"
        )
    with pytest.raises(EntradaInvalida):
        calcular_prazos(**BASE, data_referencia=date(2026, 12, 16), resumo_fatos="x" * 1001)


def test_webhook_eventos_marcos():
    r = calcular_prazos(**BASE, data_referencia=date(2026, 12, 16))
    eventos = r["webhook_vencimento"]["eventos"]
    assert [e["dias_para_o_limite"] for e in eventos] == [30, 7, 1, 0]
    assert eventos[-1]["evento"] == "med.prazo.ultimo_dia"
    assert len({e["idempotencia"] for e in eventos}) == 4
