"""
Projeto BASE_SERVICOS
Versão 0.2.1
"""

from src.leitor import LeitorRelatorio
from src.normalizador import NormalizadorServicos


CONTRATO_TESTE = 661


def main():

    print("=" * 60)
    print("Projeto BASE_SERVICOS")
    print("Versão 0.2.1")
    print("=" * 60)

    leitor = LeitorRelatorio()

    df = leitor.carregar()

    contrato = df.loc[df["Nº"] == CONTRATO_TESTE]

    if contrato.empty:

        print(f"\nContrato {CONTRATO_TESTE} não encontrado.")

        return

    registro = contrato.iloc[0]

    print(f"\nContrato : {registro['Nº']}")
    print(f"Cliente  : {registro['Cliente']}")

    normalizador = NormalizadorServicos()

    servicos = normalizador.normalizar(
        registro["Serviços"]
    )
    """
    # -------------------------
    print("\n=== DEBUG ===")
    print(type(servicos))
    print(servicos)

    if servicos:
        print("\nPrimeiro serviço:")
        print(servicos[0])
        print("Chaves:", servicos[0].keys())
    print("=== FIM DEBUG ===\n")
    # -------------------------
    """

    print("\nSERVIÇOS")

    print("-" * 60)

    for servico in servicos:

        print()

        print(f"Serviço {servico['seq']:02d}")

        print(f"  Código.....: {servico['codigo']}")

        print(f"  Plano......: {servico['plano']}")

        print(f"  Categoria..: {servico['categoria']}")

        print("-" * 60)

        print(f"Total de serviços: {len(servicos)}")


if __name__ == "__main__":
    main()