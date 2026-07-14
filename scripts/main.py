"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : main.py
Versão  : 0.2.0
=========================================================
"""

from pathlib import Path

from src.base_servicos import BaseServicos
from src.inspector import Inspector
from src.exportador import Exportador


BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO_ENTRADA = (
    BASE_DIR / "dados" / "RELATORIO_PADRONIZADO.xlsx"
)
ARQUIVO_SAIDA = (
    BASE_DIR / "saida" / "RELATORIO_INSPECTOR.xlsx"
)


def main() -> None:
    print("=" * 60)
    print("PROJETO BASE_SERVICOS")
    print("INSPECTOR v0.2.0")
    print("=" * 60)

    base = BaseServicos(ARQUIVO_ENTRADA)
    base.abrir()

    print(f"Contratos encontrados : {base.total_contratos}")

    inspector = Inspector()
    exportador = Exportador()
    fichas = []

    for contrato in base.contratos():
        fichas.extend(
            inspector.analisar(
                linha=contrato["linha"],
                cliente=contrato["cliente"],
                texto_servicos=contrato["servicos"]
            )
        )

    exportador.exportar(
        fichas=fichas,
        arquivo_saida=ARQUIVO_SAIDA
    )

    total_servicos = len(fichas)
    servicos_validos = sum(
        1 for ficha in fichas
        if ficha.valido
    )
    servicos_invalidos = total_servicos - servicos_validos
    total_problemas = inspector.total_problemas(fichas)

    print()
    print("=" * 60)
    print("RESUMO DA INSPEÇÃO")
    print("=" * 60)
    print(f"Contratos...............: {base.total_contratos}")
    print(f"Serviços analisados.....: {total_servicos}")
    print(f"Serviços válidos........: {servicos_validos}")
    print(f"Serviços com problemas..: {servicos_invalidos}")
    print(f"Problemas encontrados...: {total_problemas}")
    print()
    print(f"Relatório gerado: {ARQUIVO_SAIDA}")
    print()
    print("Fim da inspeção.")


if __name__ == "__main__":
    main()
