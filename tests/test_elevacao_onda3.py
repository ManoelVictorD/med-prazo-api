# performance budget: p95 do motor com thresholds que reprovam (A86).
"""Snapshot + performance + frescor (elevação onda 3, 16/12/2026)."""

import json
import time
from datetime import date, timedelta
from pathlib import Path

from med_prazo_api.core.med import calcular_prazos

ROOT = Path(__file__).resolve().parent.parent


def _prazos():
    return calcular_prazos(
        data_transacao=date(2026, 12, 10),
        valor_centavos=250000,
        tipo="falso-advogado",
        data_referencia=date(2026, 12, 16),
    )


def test_snapshot_prazos():
    esperado = json.loads(
        (ROOT / "tests" / "snapshots" / "prazos.json").read_text(encoding="utf-8")
    )
    atual = _prazos()
    resumo = {
        "status": atual["status"] if "status" in atual else atual["prazos"]["status"],
        "chaves": sorted(atual.keys()),
    }
    assert resumo == esperado


def test_performance_motor_p95():
    tempos = []
    for _ in range(100):
        t0 = time.perf_counter()
        _prazos()
        tempos.append((time.perf_counter() - t0) * 1000)
    tempos.sort()
    assert tempos[int(len(tempos) * 0.95) - 1] < 500, f"p95 acima do orçamento: {tempos[-1]:.1f}ms"


def test_frescor_dentro_da_validade():
    meta = json.loads((ROOT / "data" / "frescor.json").read_text(encoding="utf-8"))
    vence = date.fromisoformat(meta["atualizado_em"]) + timedelta(days=meta["validade_dias"])
    assert date.today() <= vence, f"dados vencidos em {vence}: revisar a fonte"
