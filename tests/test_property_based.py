"""Property-based do motor com gerador semeado (ESP-14, 22/12/2026).

Executa na suite do CI (pytest) sem biblioteca nova: a semente fixa
reexecuta a mesma sequencia de casos. Invariantes: limite sempre 80
dias apos a transacao, dias restantes coerentes com a referencia,
urgencia monotonicamente mais grave ao aproximar do limite, analise
antes da resposta, checklist nao vazio sem duplicar e valor formatado
preservando os centavos.
"""

from __future__ import annotations

import re
from datetime import date, timedelta

from med_prazo_api.core.dados import tipos_golpe
from med_prazo_api.core.med import calcular_prazos, checklist, formatar_brl

CASOS = 400
GRAVIDADE = {"normal": 0, "alta": 1, "critica": 2, "vencido": 3}


class Gerador:
    """PRNG com semente (LCG) so para gerar casos de teste reproduziveis."""

    def __init__(self, semente: int) -> None:
        self._estado = semente & 0xFFFFFFFF

    def _proximo(self) -> int:
        self._estado = (self._estado * 1664525 + 1013904223) & 0xFFFFFFFF
        return self._estado

    def random(self) -> float:
        return self._proximo() / 0x100000000

    def randrange(self, *args: int) -> int:
        inicio, fim = (0, args[0]) if len(args) == 1 else args
        return inicio + self._proximo() % (fim - inicio)

    def choice(self, opcoes):
        return opcoes[self.randrange(len(opcoes))]

    def uniform(self, inicio: float, fim: float) -> float:
        return inicio + self.random() * (fim - inicio)


def _caso(rand: Gerador) -> dict:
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
    rand = Gerador(20261222)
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
    rand = Gerador(20261223)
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
    rand = Gerador(20261224)
    for _ in range(CASOS):
        centavos = rand.randrange(0, 100_000_001)
        texto = formatar_brl(centavos)
        digitos = re.sub(r"[^0-9]", "", texto)
        assert int(digitos) == centavos
        assert texto.startswith("R$ ")
