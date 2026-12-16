"""Demo estática espelha o motor e os dados embarcados."""

import json
import re
from pathlib import Path

from med_prazo_api.core.dados import tipos_golpe

RAIZ = Path(__file__).resolve().parent.parent
DEMO = RAIZ / "demo"


def test_demo_data_espelha_tipos():
    demo = json.loads((DEMO / "demo-data.json").read_text(encoding="utf-8"))
    assert [t["slug"] for t in demo["tipos_golpe"]] == [t["slug"] for t in tipos_golpe()]
    for demo_tipo, real in zip(demo["tipos_golpe"], tipos_golpe(), strict=True):
        assert demo_tipo["checklist"] == real["checklist"]


def test_demo_espelha_o_motor():
    js = (DEMO / "app.js").read_text(encoding="utf-8")
    for trecho in ("80", "2027-03-01", "textContent"):
        assert trecho in js
    assert "innerHTML" not in js  # saída só via textContent (anti-XSS)


def test_demo_sem_recursos_externos():
    html = (DEMO / "index.html").read_text(encoding="utf-8")
    assert not re.search(r'(?:src|href)="https?://', html)
    assert "Content-Security-Policy" in html
    assert "med-prazo-api" in html


def test_demo_identidade_propria():
    css = (DEMO / "styles.css").read_text(encoding="utf-8")
    assert "#7A1E2B" in css  # bordô próprio, distinto do modelo
