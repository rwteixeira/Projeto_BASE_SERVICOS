"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : main.py
Versão  : 0.1.0
=========================================================

Fluxo do programa:

BASE_SERVICOS.xlsx
        │
        ▼
BaseServicos
        │
        ▼
Inspector
        │
        ▼
Exportador
        │
        ▼
RELATORIO_INSPECTOR.xlsx
"""

from src.base_servicos import BaseServicos
from src.inspector import Inspector
from src.exportador import Exportador

from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

ARQUIVO_ENTRADA = BASE_DIR / "dados" / "RELATORIO_PADRONIZADO.xlsx"
ARQUIVO_SAIDA = BASE_DIR / "saida" / "RELATORIO_INSPECTOR.xlsx"

def main():

    print("=" * 60)
    print("PROJETO BASE_SERVICOS")
    print("INSPECTOR v0.1.0")
    print("=" * 60)

    # --------------------------------------------------
    # Abre a base
    # --------------------------------------------------

    base = BaseServicos(ARQUIVO_ENTRADA)
    base.abrir()

    print(f"Contratos encontrados : {base.total_contratos}")

    # --------------------------------------------------
    # Inicializa os componentes
    # --------------------------------------------------

    inspector = Inspector()
    exportador = Exportador()

    fichas = []

    # --------------------------------------------------
    # Processa todos os contratos
    # --------------------------------------------------

    for contrato in base.contratos():

        resultado = inspector.analisar(

            linha=contrato["linha"],

            cliente=contrato["cliente"],

            texto_servicos=contrato["servicos"]

        )

        fichas.extend(resultado)

    # --------------------------------------------------
    # Exporta relatório
    # --------------------------------------------------

    exportador.exportar(

        fichas=fichas,

        arquivo_saida=ARQUIVO_SAIDA

    )

    # --------------------------------------------------
    # Estatísticas
    # --------------------------------------------------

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