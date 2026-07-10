"""
==========================================================
Projeto........: BASE_SERVICOS
Arquivo........: leitor.py
Versão.........: 0.2.0
Autor..........: Ricardo Wagner Teixeira
Arquitetura....: Projeto desenvolvido em conjunto com Nilix
Objetivo.......: Leitura do relatório do ERP
==========================================================
"""

from pathlib import Path
import pandas as pd


class LeitorRelatorio:
    """
    Responsável por localizar e carregar o relatório do ERP.
    """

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
    