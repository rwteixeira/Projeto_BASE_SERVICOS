"""
Projeto BASE_SERVICOS
Módulo de leitura do relatório ERP
Versão 0.2.1
"""

from pathlib import Path
import pandas as pd


class LeitorRelatorio:

    def __init__(self):

        self.pasta_raiz = Path(__file__).resolve().parent.parent
        self.pasta_dados = self.pasta_raiz / "dados"

    def carregar(self):

        arquivos = list(self.pasta_dados.glob("*.xlsx"))

        if not arquivos:
            raise FileNotFoundError(
                "Nenhum arquivo Excel encontrado na pasta 'dados'."
            )

        arquivo = arquivos[0]

        print(f"\nArquivo localizado: {arquivo.name}")

        df = pd.read_excel(
            arquivo,
            engine="openpyxl"
        )

        return df