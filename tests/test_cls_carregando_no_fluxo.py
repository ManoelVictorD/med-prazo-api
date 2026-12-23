"""Regressao CLS 2026-12-23 (AUD-04, classe F103).

Erro: o aviso de carregamento era inserido e removido no fluxo do
formulario; em 1920x1080 isso deslocava o botao e o painel de prazos
e o CLS medido na demo real (demo/, artefato do Pages) foi 0,1525,
acima do teto de 0,1. Correcao: aviso flutuante fora do fluxo e
estado inicial pre-renderizado no HTML (opcoes, contador, versao).
"""

import json
import re
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
DEMO = RAIZ / "demo"


def test_carregando_fora_do_fluxo_nao_empurra_paineis():
    css = (DEMO / "styles.css").read_text(encoding="utf-8")
    bloco = re.search(r"\.estado-carregando\{([^}]*)\}", css)
    assert bloco, "regra .estado-carregando ausente"
    assert "position:absolute" in bloco.group(1)
    js = (DEMO / "app.js").read_text(encoding="utf-8")
    assert "erro.before(carregando)" not in js


def test_estado_inicial_pre_renderizado_igual_aos_dados():
    dados = json.loads((DEMO / "demo-data.json").read_text(encoding="utf-8"))
    html = (DEMO / "index.html").read_text(encoding="utf-8")
    opcoes = re.findall(r'<option value="([^"]+)">([^<]+)</option>', html)
    assert opcoes == [(t["slug"], t["nome"]) for t in dados["tipos_golpe"]]
    assert f'id="contador-tipos">{len(dados["tipos_golpe"])}<' in html
    assert f'id="versao-dados">{dados["versao_dados"]}<' in html
    js = (DEMO / "app.js").read_text(encoding="utf-8")
    # Sem duplicar opcoes quando o HTML ja vem pre-renderizado.
    assert "seletor.options.length === 0" in js
