"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : base_servicos.py
Versão  : 0.1.0
=========================================================
"""

from openpyxl import load_workbook


class BaseServicos:
    """
    Responsável apenas por ler a planilha BASE_SERVICOS.xlsx
    e disponibilizar os contratos para o Inspector.
    """

    def __init__(self, arquivo_excel: str):

        self.arquivo_excel = arquivo_excel

        self.workbook = None
        self.planilha = None

        self.colunas = {}

    # ---------------------------------------------------------

    def abrir(self):

        self.workbook = load_workbook(
            filename=self.arquivo_excel,
            data_only=True
        )

        self.planilha = self.workbook.active

        self._mapear_colunas()

    # ---------------------------------------------------------

    def _mapear_colunas(self):

        self.colunas.clear()

        for coluna, celula in enumerate(self.planilha[1], start=1):

            if celula.value is None:
                continue

            nome = str(celula.value).strip().upper()

            self.colunas[nome] = coluna

    # ---------------------------------------------------------

    def _valor(self, linha, nome_coluna):

        coluna = self.colunas[nome_coluna.upper()]

        valor = self.planilha.cell(
            row=linha,
            column=coluna
        ).value

        if valor is None:
            return ""

        return str(valor).strip()

    # ---------------------------------------------------------

    @property
    def total_contratos(self):

        return self.planilha.max_row - 1

    # ---------------------------------------------------------

    def contratos(self):
        """
        Retorna um contrato por vez.

        Estrutura:

        {
            "linha": 15,
            "cliente": "...",
            "servicos": "..."
        }
        """

        for linha in range(2, self.planilha.max_row + 1):

            yield {

                "linha": linha,

                "cliente": self._valor(
                    linha,
                    "CLIENTE"
                ),

                "servicos": self._valor(
                    linha,
                    "SERVIÇOS"
                )

            }