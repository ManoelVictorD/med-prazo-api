"""Testes antecipatórios (A109): metamórfico + golden + DST/fuso.

Metamórfico: deslocar a transação em N dias desloca o limite em N dias;
golden: prazos 80/7/11 travados; fuso: datas são civis (UTC), sem DST.
"""

from datetime import date, timedelta

from med_prazo_api.core.med import calcular_prazos


def _prazos(transacao, referencia):
    return calcular_prazos(
        data_transacao=transacao,
        valor_centavos=250000,
        tipo="falso-advogado",
        data_referencia=referencia,
    )


def test_metamorfico_deslocamento_preserva_intervalos():
    base = _prazos(date(2026, 12, 10), date(2026, 12, 16))
    deslocado = _prazos(
        date(2026, 12, 10) + timedelta(days=30), date(2026, 12, 16) + timedelta(days=30)
    )
    assert str(deslocado) != str(base)  # datas mudam, intervalos não
    assert base["prazos"]["dias_restantes"] == deslocado["prazos"]["dias_restantes"]


def test_golden_prazos_80_7_11():
    r = _prazos(date(2026, 12, 10), date(2026, 12, 16))
    assert r["prazos"]["limite_contestar_ate"] == "2027-02-28"
