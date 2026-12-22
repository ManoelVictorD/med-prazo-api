"""Property-based do motor com gerador semeado (ESP-14, 22/12/2026).

Executa na suite do CI (pytest) sem biblioteca nova: a semente fixa
reexecuta a mesma sequencia de casos. Invariantes: limite sempre 80
dias apos a transacao, dias restantes coerentes com a referencia,
urgencia monotonicamente mais grave ao aproximar do limite, analise
antes da resposta, checklist nao vazio sem duplicar e valor formatado
preservando os centavos.
"""

from __future__ import annotations

import random
import re
from datetime import date, timedelta

from med_prazo_api.core.dados import tipos_golpe
from med_prazo_api.core.med import calcular_prazos, checklist, formatar_brl

CASOS = 400
GRAVIDADE = {"normal": 0, "alta": 1, "critica": 2, "vencido": 3}


def _caso(rand: random.Random) -> dict:
    transacao = date(2026, 1, 1) + timedelta(days=rand.randrange(700))
    referencia = transacao + timedelta(days=rand.randrange(0, 140))
    contestacao = None
    if rand.random() < 0.5:
        contestacao = transacao + timedelta(days=rand.randrange(0, 120))
    return {
        "data_transacao": transacao,
        "valor_centavos": rand.randrange(1, 10_000_001),
        "tipo": rand.choice([t["slug"] for t in tipos_golpe()]),
        "data_referencia": referencia,
        "data_contestacao": contestacao,
    }


def test_limite_e_dias_restantes_coerentes() -> None:
    rand = random.Random(20261222)
    for _ in range(CASOS):
        caso = _caso(rand)
        r = calcular_prazos(**caso)
        limite = caso["data_transacao"] + timedelta(days=80)
        assert r["prazos"]["limite_contestar_ate"] == limite.isoformat()
        assert r["prazos"]["dias_restantes"] == (limite - caso["data_referencia"]).days
        restantes = r["prazos"]["dias_restantes"]
        if restantes < 0:
            assert r["prazos"]["status"] == "prazo_vencido"
        elif restantes == 0:
            assert r["prazos"]["status"] == "ultimo_dia"
        else:
            assert r["prazos"]["status"] == "dentro_do_prazo"
        analise = date.fromisoformat(r["prazos"]["analise_bancos_recebedores_ate"])
        resposta = date.fromisoformat(r["prazos"]["resposta_procedencia_ate"])
        assert analise < resposta
        assert (resposta - analise).days == 4


def test_urgencia_so_agrava_com_o_tempo() -> None:
    rand = random.Random(20261223)
    for _ in range(CASOS):
        caso = _caso(rand)
        cedo = calcular_prazos(**caso)
        tarde = calcular_prazos(
            **{**caso, "data_referencia": caso["data_referencia"] + timedelta(days=30)}
        )
        assert GRAVIDADE[tarde["prazos"]["urgencia"]] >= GRAVIDADE[cedo["prazos"]["urgencia"]]
        assert tarde["prazos"]["dias_restantes"] == cedo["prazos"]["dias_restantes"] - 30


def test_checklist_nao_vazio_sem_duplicar_para_todo_tipo() -> None:
    for tipo in tipos_golpe():
        itens = checklist(tipo["slug"])
        assert len(itens) >= 8
        assert len({i["item"] for i in itens}) == len(itens)
        assert any(i["obrigatorio"] for i in itens)


def test_formatar_brl_preserva_centavos() -> None:
    rand = random.Random(20261224)
    for _ in range(CASOS):
        centavos = rand.randrange(0, 100_000_001)
        texto = formatar_brl(centavos)
        digitos = re.sub(r"[^0-9]", "", texto)
        assert int(digitos) == centavos
        assert texto.startswith("R$ ")
