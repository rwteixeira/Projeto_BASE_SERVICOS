from dataclasses import dataclass, field
import re

@dataclass
class FichaInspecao:
    numero_contrato: str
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
        return not self.problemas

class Inspector:
    def analisar(self, numero_contrato: str, linha: int, cliente: str, texto_servicos: str) -> list[FichaInspecao]:
        if texto_servicos is None or not str(texto_servicos).strip():
            return []
        return [self._analisar_servico(numero_contrato, linha, cliente, s) for s in self._separar_servicos(str(texto_servicos).strip())]

    def _separar_servicos(self, texto: str) -> list[str]:
        texto = re.sub(r"\s+", " ", texto.replace("\r", " ").replace("\n", " ")).strip()
        partes = re.split(r"(?=C[ÓO]D(?:IGO)?\s)", texto, flags=re.IGNORECASE)
        return [p.strip(" ,;") for p in partes if p.strip(" ,;")]

    def _analisar_servico(self, numero_contrato: str, linha: int, cliente: str, servico: str) -> FichaInspecao:
        campos = [c.strip() for c in servico.split("|")]
        ficha = FichaInspecao(numero_contrato, linha, cliente, servico, quantidade_campos=len(campos))
        if len(campos) >= 1: ficha.codigo = campos[0]
        if len(campos) >= 2: ficha.plano = campos[1]
        if len(campos) >= 3: ficha.categoria = campos[2]
        self._validar(ficha)
        return ficha

    def _validar(self, ficha: FichaInspecao) -> None:
        if ficha.quantidade_campos != 3:
            ficha.problemas.append(f"Estrutura inválida ({ficha.quantidade_campos} campos).")
        if not ficha.codigo.strip(): ficha.problemas.append("Código vazio.")
        if not ficha.plano.strip(): ficha.problemas.append("Plano vazio.")
        if not ficha.categoria.strip(): ficha.problemas.append("Categoria vazia.")

    @staticmethod
    def total_problemas(fichas: list[FichaInspecao]) -> int:
        return sum(len(f.problemas) for f in fichas)
