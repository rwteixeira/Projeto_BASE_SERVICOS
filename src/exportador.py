from pathlib import Path
from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill
from openpyxl.worksheet.table import Table, TableStyleInfo

class Exportador:
    CABECALHO = ["Nº Contrato", "Cliente", "Serviço Original", "Código", "Plano", "Categoria", "Qtd Campos", "Válido", "Problemas", "Linha Excel"]

    def exportar(self, fichas, resultado_sentinela, arquivo_saida) -> None:
        arquivo_saida = Path(arquivo_saida)
        arquivo_saida.parent.mkdir(parents=True, exist_ok=True)
        wb = Workbook()
        ws = wb.active
        ws.title = "Relatório Inspector"
        ws.append(self.CABECALHO)
        for f in fichas:
            ws.append([f.numero_contrato, f.cliente, f.servico_original, f.codigo, f.plano, f.categoria, f.quantidade_campos, "SIM" if f.valido else "NÃO", " | ".join(f.problemas), f.linha_planilha])
        self._formatar_relatorio(ws, len(fichas) + 1)
        self._criar_resumo(wb, resultado_sentinela)
        wb.save(arquivo_saida)

    def _formatar_relatorio(self, ws, ultima_linha: int) -> None:
        fill = PatternFill(fill_type="solid", fgColor="1F4E78")
        font = Font(color="FFFFFF", bold=True)
        for c in ws[1]:
            c.fill = fill; c.font = font; c.alignment = Alignment(horizontal="center", vertical="center")
        ws.freeze_panes = "A2"
        ws.auto_filter.ref = f"A1:J{ultima_linha}"
        for col, largura in {"A":14,"B":42,"C":72,"D":22,"E":24,"F":28,"G":12,"H":10,"I":60,"J":12}.items():
            ws.column_dimensions[col].width = largura
        for linha in range(2, ultima_linha + 1):
            ws.cell(linha, 3).alignment = Alignment(wrap_text=True)
            ws.cell(linha, 9).alignment = Alignment(wrap_text=True)
            if ws.cell(linha, 8).value == "NÃO":
                for coluna in range(1, 11):
                    ws.cell(linha, coluna).fill = PatternFill(fill_type="solid", fgColor="FCE4D6")
        if ultima_linha >= 2:
            tabela = Table(displayName="TabelaInspector", ref=f"A1:J{ultima_linha}")
            tabela.tableStyleInfo = TableStyleInfo(name="TableStyleMedium2", showFirstColumn=False, showLastColumn=False, showRowStripes=True, showColumnStripes=False)
            ws.add_table(tabela)

    def _criar_resumo(self, wb, r) -> None:
        ws = wb.create_sheet("Resumo", 0)
        qualidade = r.total_validos / r.total_servicos if r.total_servicos else 0
        for linha in [("Indicador","Valor"),("Status da Sentinela",r.status),("Data da execução",r.data_execucao),("Serviços analisados",r.total_servicos),("Serviços válidos",r.total_validos),("Serviços com problemas",r.total_invalidos),("Problemas encontrados",r.total_problemas),("Novos problemas",r.novos_problemas),("Problemas resolvidos",r.problemas_resolvidos),("Índice de qualidade",qualidade)]:
            ws.append(linha)
        for c in ws[1]:
            c.font = Font(bold=True, color="FFFFFF"); c.fill = PatternFill(fill_type="solid", fgColor="1F4E78")
        ws["B10"].number_format = "0.00%"
        ws.column_dimensions["A"].width = 30
        ws.column_dimensions["B"].width = 24
