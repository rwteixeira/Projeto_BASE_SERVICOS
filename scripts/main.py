"""
Projeto BASE_SERVICOS
Versão 0.3.0
"""

from src.leitor import LeitorRelatorio
from src.montador_base import MontadorBaseServicos


def main():

    print("=" * 60)
    print("Projeto BASE_SERVICOS")
    print("Versão 0.3.0")
    print("=" * 60)

    leitor = LeitorRelatorio()

    df = leitor.carregar()

    montador = MontadorBaseServicos()

    base = montador.montar(df)

    print()

    print(f"Contratos processados : {montador.total_contratos}")

    print(f"Serviços encontrados  : {montador.total_servicos}")

    print()

    print("Primeiros registros da BASE_SERVICOS")

    print("-" * 60)

    for registro in base[:10]:

        print(f"Contrato : {registro['contrato']}")

        print(f"Cliente  : {registro['cliente']}")

        print(f"Código   : {registro['codigo']}")

        print(f"Plano    : {registro['plano']}")

        print(f"Categoria: {registro['categoria']}")

        print("-" * 60)

    print()

    print("BASE_SERVICOS criada com sucesso.")


if __name__ == "__main__":
    main()