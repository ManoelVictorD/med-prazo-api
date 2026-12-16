"""CLI: tipos, prazos (texto e JSON), metodologia e erro limpo."""

import json

from med_prazo_api.cli import main


def test_cli_tipos(capsys):
    assert main(["tipos"]) == 0
    saida = capsys.readouterr().out
    assert "falso-advogado" in saida and "loja-falsa" in saida


def test_cli_prazos_texto(capsys):
    assert (
        main(
            [
                "prazos",
                "--data-transacao",
                "2026-12-10",
                "--valor-centavos",
                "250000",
                "--tipo",
                "falso-advogado",
                "--data-referencia",
                "2026-12-16",
            ]
        )
        == 0
    )
    saida = capsys.readouterr().out
    assert "2027-02-28" in saida and "Checklist" in saida


def test_cli_prazos_json(capsys):
    assert (
        main(
            [
                "prazos",
                "--data-transacao",
                "2026-12-10",
                "--valor-centavos",
                "250000",
                "--tipo",
                "loja-falsa",
                "--data-referencia",
                "2026-12-16",
                "--json",
            ]
        )
        == 0
    )
    corpo = json.loads(capsys.readouterr().out)
    assert corpo["prazos"]["limite_contestar_ate"] == "2027-02-28"


def test_cli_metodologia(capsys):
    assert main(["metodologia"]) == 0
    assert "80 dias" in capsys.readouterr().out


def test_cli_erro_limpo(capsys):
    assert (
        main(
            ["prazos", "--data-transacao", "2026-12-10", "--valor-centavos", "0", "--tipo", "outro"]
        )
        == 2
    )
    assert "Erro" in capsys.readouterr().err
