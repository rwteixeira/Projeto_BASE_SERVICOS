"""
=========================================================
Projeto : BASE_SERVICOS
Arquivo : sentinela.py
Versão  : 0.3.0
=========================================================
"""

from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime
from pathlib import Path
import json


@dataclass
class ResultadoSentinela:
    status: str
    total_servicos: int
    total_validos: int
    total_invalidos: int
    total_problemas: int
    novos_problemas: int
    problemas_resolvidos: int
    data_execucao: str


class SentinelaEstrutural:
    """Compara os problemas atuais com a execução anterior."""

    def __init__(self, arquivo_historico: str | Path):
        self.arquivo_historico = Path(arquivo_historico)

    def executar(self, fichas) -> ResultadoSentinela:
        atuais = self._assinaturas_problemas(fichas)
        anteriores = self._carregar_assinaturas_anteriores()

        novos = atuais - anteriores
        resolvidos = anteriores - atuais

        total_servicos = len(fichas)
        total_validos = sum(1 for ficha in fichas if ficha.valido)
        total_invalidos = total_servicos - total_validos
        total_problemas = sum(len(ficha.problemas) for ficha in fichas)

        resultado = ResultadoSentinela(
            status="APROVADO" if total_invalidos == 0 else "ATENÇÃO",
            total_servicos=total_servicos,
            total_validos=total_validos,
            total_invalidos=total_invalidos,
            total_problemas=total_problemas,
            novos_problemas=len(novos),
            problemas_resolvidos=len(resolvidos),
            data_execucao=datetime.now().isoformat(timespec="seconds")
        )

        self._salvar_historico(resultado, atuais)
        return resultado

    @staticmethod
    def _assinaturas_problemas(fichas) -> set[str]:
        assinaturas = set()

        for ficha in fichas:
            if ficha.valido:
                continue

            for problema in ficha.problemas:
                assinatura = "||".join([
                    str(ficha.linha_planilha),
                    ficha.cliente.strip(),
                    ficha.servico_original.strip(),
                    problema.strip()
                ])
                assinaturas.add(assinatura)

        return assinaturas

    def _carregar_assinaturas_anteriores(self) -> set[str]:
        if not self.arquivo_historico.exists():
            return set()

        try:
            dados = json.loads(self.arquivo_historico.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return set()

        return set(dados.get("assinaturas_problemas", []))

    def _salvar_historico(self, resultado: ResultadoSentinela, assinaturas: set[str]) -> None:
        self.arquivo_historico.parent.mkdir(parents=True, exist_ok=True)

        dados = {
            "data_execucao": resultado.data_execucao,
            "status": resultado.status,
            "total_servicos": resultado.total_servicos,
            "total_validos": resultado.total_validos,
            "total_invalidos": resultado.total_invalidos,
            "total_problemas": resultado.total_problemas,
            "novos_problemas": resultado.novos_problemas,
            "problemas_resolvidos": resultado.problemas_resolvidos,
            "assinaturas_problemas": sorted(assinaturas)
        }

        self.arquivo_historico.write_text(
            json.dumps(dados, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
