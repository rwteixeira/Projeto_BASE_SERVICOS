"""
Projeto BASE_SERVICOS
Normalização da coluna Serviços
Versão 0.2.2
"""


class NormalizadorServicos:

    def normalizar(self, texto):

        if texto is None:
            return []

        texto = str(texto).strip()

        if texto == "":
            return []

        resultado = []

        itens = texto.split(",")

        for sequencia, item in enumerate(itens, start=1):

            item = item.strip()

            if item:

                resultado.append(
                    self._estruturar_servico(
                        sequencia,
                        item
                    )
                )

        return resultado

    def _estruturar_servico(self, sequencia, texto):

        partes = texto.split("|")

        partes = [parte.strip() for parte in partes]

        while len(partes) < 3:
            partes.append("")

        codigo = partes[0].replace("CÓD", "").strip()

        return {

            "seq": sequencia,

            "texto_original": texto,

            "codigo": codigo,

            "plano": partes[1],

            "categoria": partes[2]
        }