"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : inspector.py
Versão  : 0.1.1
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
    def valido(self):
        return len(self.problemas) == 0


class Inspector:

    def analisar(self, linha: int, cliente: str, texto_servicos: str):
        fichas = []

        if texto_servicos is None:
            return fichas

        texto = str(texto_servicos).strip()

        if not texto:
            return fichas

        for servico in self._separar_servicos(texto):
            fichas.append(
                self._analisar_servico(
                    linha,
                    cliente,
                    servico
                )
            )

        return fichas

    def _separar_servicos(self, texto: str):
        texto = texto.replace("\r", " ").replace("\n", " ")
        texto = re.sub(r"\s+", " ", texto).strip()

        partes = re.split(r'(?=C[ÓO]D\s)', texto, flags=re.IGNORECASE)

        servicos = []

        for parte in partes:
            parte = parte.strip(" ,;")

            if parte:
                servicos.append(parte)

        return servicos

    def _analisar_servico(self, linha, cliente, servico):

        campos = [c.strip() for c in servico.split("|")]

        ficha = FichaInspecao(
            linha_planilha=linha,
            cliente=cliente,
            servico_original=servico,
            quantidade_campos=len(campos)
        )

        if len(campos) > 0:
            ficha.codigo = campos[0]

        if len(campos) > 1:
            ficha.plano = campos[1]

        if len(campos) > 2:
            ficha.categoria = campos[2]

        self._validar(ficha)

        return ficha

    def _validar(self, ficha):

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

    def total_problemas(self, fichas):
        return sum(len(f.problemas) for f in fichas)
