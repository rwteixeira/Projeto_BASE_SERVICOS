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
    def __init__(self, arquivo_historico: str | Path):
        self.arquivo_historico = Path(arquivo_historico)

    def executar(self, fichas) -> ResultadoSentinela:
        atuais = self._assinaturas_problemas(fichas)
        anteriores = self._carregar_assinaturas_anteriores()
        total = len(fichas)
        validos = sum(1 for f in fichas if f.valido)
        resultado = ResultadoSentinela(
            "APROVADO" if validos == total else "ATENÇÃO",
            total,
            validos,
            total - validos,
            sum(len(f.problemas) for f in fichas),
            len(atuais - anteriores),
            len(anteriores - atuais),
            datetime.now().isoformat(timespec="seconds"),
        )
        self._salvar_historico(resultado, atuais)
        return resultado

    @staticmethod
    def _assinaturas_problemas(fichas) -> set[str]:
        assinaturas = set()
        for ficha in fichas:
            for problema in ficha.problemas:
                assinaturas.add("||".join([ficha.numero_contrato.strip(), ficha.cliente.strip(), ficha.servico_original.strip(), problema.strip()]))
        return assinaturas

    def _carregar_assinaturas_anteriores(self) -> set[str]:
        if not self.arquivo_historico.exists():
            return set()
        try:
            dados = json.loads(self.arquivo_historico.read_text(encoding="utf-8"))
            return set(dados.get("assinaturas_problemas", []))
        except (json.JSONDecodeError, OSError):
            return set()

    def _salvar_historico(self, resultado: ResultadoSentinela, assinaturas: set[str]) -> None:
        self.arquivo_historico.parent.mkdir(parents=True, exist_ok=True)
        dados = {**resultado.__dict__, "assinaturas_problemas": sorted(assinaturas)}
        self.arquivo_historico.write_text(json.dumps(dados, ensure_ascii=False, indent=2), encoding="utf-8")
