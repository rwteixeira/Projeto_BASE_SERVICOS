"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : inspector.py
Versão  : 0.2.0
=========================================================
"""

from dataclasses import dataclass, field
import re


@dataclass
class FichaInspecao:
    linha_planilha: int
    cliente: str
    servico_original: str
    codigo: str = ""
    plano: str = ""
    categoria: str = ""
    quantidade_campos: int = 0
    problemas: list[str] = field(default_factory=list)

    @property
    def valido(self) -> bool:
        return len(self.problemas) == 0


class Inspector:
    """Separa e inspeciona os serviços de cada contrato."""

    def analisar(
        self,
        linha: int,
        cliente: str,
        texto_servicos: str
    ) -> list[FichaInspecao]:
        fichas: list[FichaInspecao] = []

        if texto_servicos is None:
            return fichas

        texto = str(texto_servicos).strip()
        if not texto:
            return fichas

        for servico in self._separar_servicos(texto):
            fichas.append(
                self._analisar_servico(linha, cliente, servico)
            )

        return fichas

    def _separar_servicos(self, texto: str) -> list[str]:
        texto = texto.replace("\r", " ").replace("\n", " ")
        texto = re.sub(r"\s+", " ", texto).strip()

        partes = re.split(
            r"(?=C[ÓO]D(?:IGO)?\s)",
            texto,
            flags=re.IGNORECASE
        )

        return [
            parte.strip(" ,;")
            for parte in partes
            if parte.strip(" ,;")
        ]

    def _analisar_servico(
        self,
        linha: int,
        cliente: str,
        servico: str
    ) -> FichaInspecao:
        campos = [campo.strip() for campo in servico.split("|")]

        ficha = FichaInspecao(
            linha_planilha=linha,
            cliente=cliente,
            servico_original=servico,
            quantidade_campos=len(campos)
        )

        if len(campos) >= 1:
            ficha.codigo = campos[0]

        if len(campos) >= 2:
            ficha.plano = campos[1]

        if len(campos) >= 3:
            ficha.categoria = campos[2]

        self._validar(ficha)
        return ficha

    def _validar(self, ficha: FichaInspecao) -> None:
        if ficha.quantidade_campos != 3:
            ficha.problemas.append(
                f"Estrutura inválida ({ficha.quantidade_campos} campos)."
            )

        if not ficha.codigo.strip():
            ficha.problemas.append("Código vazio.")

        if not ficha.plano.strip():
            ficha.problemas.append("Plano vazio.")

        if not ficha.categoria.strip():
            ficha.problemas.append("Categoria vazia.")

    @staticmethod
    def total_problemas(fichas: list[FichaInspecao]) -> int:
        return sum(len(ficha.problemas) for ficha in fichas)
