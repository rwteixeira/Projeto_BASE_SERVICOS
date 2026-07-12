"""
Projeto BASE_SERVICOS
Montador da BASE_SERVICOS
Versão 0.3.0
"""

from src.normalizador import NormalizadorServicos


class MontadorBaseServicos:

    def __init__(self):

        self.normalizador = NormalizadorServicos()

        self.total_contratos = 0
        self.total_servicos = 0

    def montar(self, df):

        base_servicos = []

        self.total_contratos = len(df)
        self.total_servicos = 0

        for _, contrato in df.iterrows():

            servicos = self.normalizador.normalizar(
                contrato["Serviços"]
            )

            for servico in servicos:

                registro = {

                    "contrato": contrato["Nº"],

                    "cliente": contrato["Cliente"],

                    "valor_total": contrato["Vr. Total"],

                    "seq": servico["seq"],

                    "codigo": servico["codigo"],

                    "plano": servico["plano"],

                    "categoria": servico["categoria"],

                    "texto_original": servico["texto_original"]

                }

                base_servicos.append(registro)

                self.total_servicos += 1

        return base_servicos