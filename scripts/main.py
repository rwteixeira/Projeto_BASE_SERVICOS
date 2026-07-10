"""
==========================================================
Projeto........: BASE_SERVICOS
Arquivo........: main.py
Versão.........: 0.2.0
Autor..........: Ricardo Wagner Teixeira
Arquitetura....: Projeto desenvolvido em conjunto com Nilix
Objetivo.......: Inicialização do projeto
==========================================================
"""

from src.leitor import LeitorRelatorio


def main():

    print("=" * 60)
    print("Projeto BASE_SERVICOS")
    print("Versão 0.2.0")
    print("=" * 60)

    leitor = LeitorRelatorio()

    df = leitor.carregar()

    print("\nRelatório carregado com sucesso.")

    print(f"\nContratos encontrados : {len(df)}")
    print(f"Colunas...............: {len(df.columns)}")


if __name__ == "__main__":
    main()