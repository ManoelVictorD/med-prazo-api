"""CLI do med-prazo-api: tipos, prazos, metodologia e servidor."""

from __future__ import annotations

import argparse
import json
import sys
from datetime import date

from .core.dados import metadados, tipos_golpe
from .core.med import EntradaInvalida, calcular_prazos, metodologia


def _data_opcional(valor: str | None) -> date | None:
    return date.fromisoformat(valor) if valor else None


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog="med-prazo-api",
        description="Prazos e checklist do MED do Pix por tipo de golpe, com fonte e data.",
    )
    sub = parser.add_subparsers(dest="comando")
    sub.add_parser("tipos", help="lista os tipos de golpe da base embarcada")
    sub.add_parser("metodologia", help="regras, fonte e versão dos dados")
    p = sub.add_parser("prazos", help="calcula prazos, checklist e modelo de contestação")
    p.add_argument("--data-transacao", required=True, help="data do Pix AAAA-MM-DD")
    p.add_argument("--valor-centavos", required=True, type=int, help="valor em centavos")
    p.add_argument("--tipo", required=True, help="slug do tipo (ex.: falso-advogado)")
    p.add_argument("--data-referencia", default=None, help="hoje simulado AAAA-MM-DD")
    p.add_argument("--data-contestacao", default=None, help="se já contestou AAAA-MM-DD")
    p.add_argument("--resumo-fatos", default=None, help="resumo curto para o modelo")
    p.add_argument("--json", action="store_true", help="saída em JSON")
    p_srv = sub.add_parser("servidor", help="sobe a API HTTP")
    p_srv.add_argument("--porta", type=int, default=8000)
    args = parser.parse_args(argv)

    if args.comando == "tipos":
        meta = metadados()
        print(f"Base embarcada {meta['versao_dados']} ({meta['atualizado_em']})")
        for item in tipos_golpe():
            print(f"{item['slug']}  {item['nome']}")
        return 0
    if args.comando == "metodologia":
        print(json.dumps(metodologia(), ensure_ascii=False, indent=2))
        return 0
    if args.comando == "prazos":
        try:
            resultado = calcular_prazos(
                data_transacao=date.fromisoformat(args.data_transacao),
                valor_centavos=args.valor_centavos,
                tipo=args.tipo,
                data_referencia=_data_opcional(args.data_referencia),
                data_contestacao=_data_opcional(args.data_contestacao),
                resumo_fatos=args.resumo_fatos,
            )
        except (ValueError, EntradaInvalida) as exc:
            print(f"Erro: {exc}", file=sys.stderr)
            return 2
        if args.json:
            print(json.dumps(resultado, ensure_ascii=False, indent=2))
        else:
            prazos = resultado["prazos"]
            print(
                f"{resultado['transacao']['valor_formatado']} em "
                f"{resultado['transacao']['data']} — {resultado['transacao']['tipo_golpe_nome']}"
            )
            print(
                f"Contestar até {prazos['limite_contestar_ate']} "
                f"({prazos['dias_restantes']} dia(s) restantes, urgência {prazos['urgencia']})"
            )
            print(f"Análise dos bancos recebedores até {prazos['analise_bancos_recebedores_ate']}")
            print(f"Resposta de procedência até {prazos['resposta_procedencia_ate']}")
            print(resultado["recomendacao"])
            print("Checklist:")
            for item in resultado["checklist_documentos"]:
                marca = "obrigatório" if item["obrigatorio"] else "se tiver"
                print(f"  [{marca}] {item['item']}")
            print(resultado["aviso"])
        return 0
    if args.comando == "servidor":
        import uvicorn

        uvicorn.run("med_prazo_api.app:create_app", factory=True, host="127.0.0.1", port=args.porta)
        return 0
    parser.print_help()
    return 0


if __name__ == "__main__":
    sys.exit(main())
