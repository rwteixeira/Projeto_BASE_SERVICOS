"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : base_servicos.py
Versão  : 0.2.0
=========================================================
"""

from __future__ import annotations

from pathlib import Path
import unicodedata

from openpyxl import load_workbook


class BaseServicos:
    """Lê o relatório do ERP e disponibiliza os contratos."""

    COLUNAS_OBRIGATORIAS = ("CLIENTE", "SERVICOS")
    LIMITE_BUSCA_CABECALHO = 30

    def __init__(self, arquivo_excel: str | Path):
        self.arquivo_excel = Path(arquivo_excel)
        self.workbook = None
        self.planilha = None
        self.colunas: dict[str, int] = {}
        self.linha_cabecalho: int | None = None
        self.primeira_linha_dados: int | None = None

    def abrir(self) -> None:
        if not self.arquivo_excel.exists():
            raise FileNotFoundError(
                f"Arquivo de entrada não encontrado:\n{self.arquivo_excel}"
            )

        self.workbook = load_workbook(
            filename=self.arquivo_excel,
            data_only=True
        )
        self.planilha = self.workbook.active

        self._localizar_cabecalho()
        self._mapear_colunas()

    def _localizar_cabecalho(self) -> None:
        limite = min(self.planilha.max_row, self.LIMITE_BUSCA_CABECALHO)

        for numero_linha in range(1, limite + 1):
            nomes = {
                self._normalizar_nome(celula.value)
                for celula in self.planilha[numero_linha]
                if celula.value is not None
            }

            if all(nome in nomes for nome in self.COLUNAS_OBRIGATORIAS):
                self.linha_cabecalho = numero_linha
                self.primeira_linha_dados = numero_linha + 1
                return

        raise ValueError(
            "Não foi possível localizar o cabeçalho do relatório. "
            "A linha do cabeçalho deve conter as colunas "
            "'Cliente' e 'Serviços'."
        )

    def _mapear_colunas(self) -> None:
        self.colunas.clear()

        for coluna, celula in enumerate(
            self.planilha[self.linha_cabecalho],
            start=1
        ):
            if celula.value is None:
                continue

            nome = self._normalizar_nome(celula.value)
            if nome:
                self.colunas[nome] = coluna

        ausentes = [
            nome
            for nome in self.COLUNAS_OBRIGATORIAS
            if nome not in self.colunas
        ]

        if ausentes:
            raise KeyError(
                "Colunas obrigatórias não encontradas: "
                f"{', '.join(ausentes)}. "
                f"Colunas disponíveis: {list(self.colunas.keys())}"
            )

    @staticmethod
    def _normalizar_nome(valor) -> str:
        if valor is None:
            return ""

        texto = str(valor)
        texto = texto.replace("\ufeff", "")
        texto = texto.replace("\xa0", " ")
        texto = " ".join(texto.strip().split())
        texto = unicodedata.normalize("NFD", texto)
        texto = "".join(
            caractere
            for caractere in texto
            if unicodedata.category(caractere) != "Mn"
        )
        return texto.upper()

    def _valor(self, linha: int, nome_coluna: str) -> str:
        chave = self._normalizar_nome(nome_coluna)

        if chave not in self.colunas:
            raise KeyError(
                f"Coluna '{nome_coluna}' não encontrada. "
                f"Colunas disponíveis: {list(self.colunas.keys())}"
            )

        valor = self.planilha.cell(
            row=linha,
            column=self.colunas[chave]
        ).value

        return "" if valor is None else str(valor).strip()

    def _linha_tem_dados(self, linha: int) -> bool:
        return bool(
            self._valor(linha, "CLIENTE")
            or self._valor(linha, "SERVICOS")
        )

    @property
    def total_contratos(self) -> int:
        if self.planilha is None or self.primeira_linha_dados is None:
            return 0

        return sum(
            1
            for linha in range(
                self.primeira_linha_dados,
                self.planilha.max_row + 1
            )
            if self._linha_tem_dados(linha)
        )

    def contratos(self):
        if self.planilha is None or self.primeira_linha_dados is None:
            raise RuntimeError(
                "O arquivo ainda não foi aberto. Execute abrir() primeiro."
            )

        for linha in range(
            self.primeira_linha_dados,
            self.planilha.max_row + 1
        ):
            if not self._linha_tem_dados(linha):
                continue

            yield {
                "linha": linha,
                "cliente": self._valor(linha, "CLIENTE"),
                "servicos": self._valor(linha, "SERVICOS")
            }
