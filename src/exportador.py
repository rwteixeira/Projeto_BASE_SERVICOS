"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : exportador.py
Versão  : 0.1.0
=========================================================
"""

from openpyxl import Workbook
from openpyxl.styles import Font


class Exportador:

    def __init__(self):

        self.workbook = Workbook()
        self.planilha = self.workbook.active
        self.planilha.title = "Relatório Inspector"

    # ---------------------------------------------------------

    def exportar(self, fichas, arquivo_saida):

        self._escrever_cabecalho()

        linha_excel = 2

        for ficha in fichas:

            self.planilha.cell(row=linha_excel, column=1).value = ficha.linha_planilha
            self.planilha.cell(row=linha_excel, column=2).value = ficha.cliente
            self.planilha.cell(row=linha_excel, column=3).value = ficha.servico_original

            self.planilha.cell(row=linha_excel, column=4).value = ficha.codigo
            self.planilha.cell(row=linha_excel, column=5).value = ficha.plano
            self.planilha.cell(row=linha_excel, column=6).value = ficha.categoria

            self.planilha.cell(row=linha_excel, column=7).value = ficha.quantidade_campos
            self.planilha.cell(row=linha_excel, column=8).value = ficha.valido

            self.planilha.cell(
                row=linha_excel,
                column=9
            ).value = " | ".join(ficha.problemas)

            linha_excel += 1

        self._ajustar_largura_colunas()

        self.workbook.save(arquivo_saida)

    # ---------------------------------------------------------

    def _escrever_cabecalho(self):

        cabecalho = [

            "Linha",

            "Cliente",

            "Serviço Original",

            "Código",

            "Plano",

            "Categoria",

            "Qtd Campos",

            "Válido",

            "Problemas"

        ]

        for coluna, titulo in enumerate(cabecalho, start=1):

            celula = self.planilha.cell(
                row=1,
                column=coluna
            )

            celula.value = titulo
            celula.font = Font(bold=True)

    # ---------------------------------------------------------

    def _ajustar_largura_colunas(self):

        larguras = {

            "A": 10,
            "B": 40,
            "C": 70,
            "D": 20,
            "E": 20,
            "F": 25,
            "G": 12,
            "H": 10,
            "I": 60

        }

        for coluna, largura in larguras.items():

            self.planilha.column_dimensions[coluna].width = largura