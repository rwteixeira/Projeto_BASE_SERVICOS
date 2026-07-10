"""
Projeto BASE_SERVICOS
Normalização da coluna Serviços
Versão 0.2.1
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

                resultado.append({
                    "seq": sequencia,
                    "texto": item
                })

        return resultado