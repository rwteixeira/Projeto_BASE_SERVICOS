"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : exportador.py
Versão  : 0.2.0
=========================================================
"""

from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo


class Exportador:
    """Gera o relatório Excel do Inspector."""

    CABECALHO = [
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

    def exportar(self, fichas, arquivo_saida) -> None:
        arquivo_saida = Path(arquivo_saida)
        arquivo_saida.parent.mkdir(parents=True, exist_ok=True)

        workbook = Workbook()
        relatorio = workbook.active
        relatorio.title = "Relatório Inspector"

        relatorio.append(self.CABECALHO)

        for ficha in fichas:
            relatorio.append([
                ficha.linha_planilha,
                ficha.cliente,
                ficha.servico_original,
                ficha.codigo,
                ficha.plano,
                ficha.categoria,
                ficha.quantidade_campos,
                "SIM" if ficha.valido else "NÃO",
                " | ".join(ficha.problemas)
            ])

        self._formatar_relatorio(relatorio, len(fichas) + 1)
        self._criar_resumo(workbook, fichas)

        workbook.save(arquivo_saida)

    def _formatar_relatorio(self, planilha, ultima_linha: int) -> None:
        preenchimento_cabecalho = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )
        fonte_cabecalho = Font(
            color="FFFFFF",
            bold=True
        )

        for celula in planilha[1]:
            celula.fill = preenchimento_cabecalho
            celula.font = fonte_cabecalho
            celula.alignment = Alignment(
                horizontal="center",
                vertical="center"
            )

        planilha.freeze_panes = "A2"
        planilha.auto_filter.ref = f"A1:I{ultima_linha}"

        larguras = {
            "A": 10,
            "B": 42,
            "C": 72,
            "D": 22,
            "E": 24,
            "F": 28,
            "G": 12,
            "H": 10,
            "I": 60
        }

        for coluna, largura in larguras.items():
            planilha.column_dimensions[coluna].width = largura

        for linha in range(2, ultima_linha + 1):
            planilha.cell(linha, 3).alignment = Alignment(wrap_text=True)
            planilha.cell(linha, 9).alignment = Alignment(wrap_text=True)

            if planilha.cell(linha, 8).value == "NÃO":
                for coluna in range(1, 10):
                    planilha.cell(linha, coluna).fill = PatternFill(
                        fill_type="solid",
                        fgColor="FCE4D6"
                    )

        if ultima_linha >= 2:
            tabela = Table(
                displayName="TabelaInspector",
                ref=f"A1:I{ultima_linha}"
            )
            tabela.tableStyleInfo = TableStyleInfo(
                name="TableStyleMedium2",
                showFirstColumn=False,
                showLastColumn=False,
                showRowStripes=True,
                showColumnStripes=False
            )
            planilha.add_table(tabela)

    def _criar_resumo(self, workbook, fichas) -> None:
        resumo = workbook.create_sheet("Resumo", 0)

        total_servicos = len(fichas)
        validos = sum(1 for ficha in fichas if ficha.valido)
        invalidos = total_servicos - validos
        total_problemas = sum(len(ficha.problemas) for ficha in fichas)
        qualidade = (
            validos / total_servicos
            if total_servicos
            else 0
        )

        dados = [
            ("Indicador", "Valor"),
            ("Serviços analisados", total_servicos),
            ("Serviços válidos", validos),
            ("Serviços com problemas", invalidos),
            ("Problemas encontrados", total_problemas),
            ("Índice de qualidade", qualidade)
        ]

        for linha in dados:
            resumo.append(linha)

        resumo["A1"].font = Font(bold=True, color="FFFFFF")
        resumo["B1"].font = Font(bold=True, color="FFFFFF")
        resumo["A1"].fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )
        resumo["B1"].fill = PatternFill(
            fill_type="solid",
            fgColor="1F4E78"
        )

        resumo["B6"].number_format = "0.00%"
        resumo.column_dimensions["A"].width = 30
        resumo.column_dimensions["B"].width = 18
