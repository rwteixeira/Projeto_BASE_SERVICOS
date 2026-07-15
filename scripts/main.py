"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : main.py
Versão  : 0.3.0
=========================================================
"""

from pathlib import Path

from src.base_servicos import BaseServicos
from src.inspector import Inspector
from src.exportador import Exportador
from src.sentinela import SentinelaEstrutural


BASE_DIR = Path(__file__).resolve().parent.parent
ARQUIVO_ENTRADA = BASE_DIR / "dados" / "RELATORIO_PADRONIZADO.xlsx"
ARQUIVO_SAIDA = BASE_DIR / "saida" / "RELATORIO_INSPECTOR.xlsx"
ARQUIVO_HISTORICO = BASE_DIR / "saida" / "historico_sentinela.json"


def main() -> None:
    print("=" * 60)
    print("PROJETO BASE_SERVICOS")
    print("SENTINELA ESTRUTURAL v0.3.0")
    print("=" * 60)

    base = BaseServicos(ARQUIVO_ENTRADA)
    base.abrir()
    print(f"Contratos encontrados : {base.total_contratos}")

    inspector = Inspector()
    fichas = []

    for contrato in base.contratos():
        fichas.extend(
            inspector.analisar(
                linha=contrato["linha"],
                cliente=contrato["cliente"],
                texto_servicos=contrato["servicos"]
            )
        )

    sentinela = SentinelaEstrutural(ARQUIVO_HISTORICO)
    resultado = sentinela.executar(fichas)

    exportador = Exportador()
    exportador.exportar(
        fichas=fichas,
        resultado_sentinela=resultado,
        arquivo_saida=ARQUIVO_SAIDA
    )

    print()
    print("=" * 60)
    print("RESUMO DA SENTINELA")
    print("=" * 60)
    print(f"Status..................: {resultado.status}")
    print(f"Contratos...............: {base.total_contratos}")
    print(f"Serviços analisados.....: {resultado.total_servicos}")
    print(f"Serviços válidos........: {resultado.total_validos}")
    print(f"Serviços com problemas..: {resultado.total_invalidos}")
    print(f"Problemas encontrados...: {resultado.total_problemas}")
    print(f"Novos problemas.........: {resultado.novos_problemas}")
    print(f"Problemas resolvidos.....: {resultado.problemas_resolvidos}")
    print()
    print(f"Relatório gerado: {ARQUIVO_SAIDA}")
    print(f"Histórico salvo : {ARQUIVO_HISTORICO}")
    print()
    print("Fim da execução.")


if __name__ == "__main__":
    main()
