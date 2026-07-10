from pathlib import Path
import pandas as pd

print("=" * 60)
print("Projeto BASE_SERVICOS")
print("Versão 0.1")
print("=" * 60)

# Localiza a pasta raiz do projeto
PASTA_RAIZ = Path(__file__).resolve().parent.parent
PASTA_DADOS = PASTA_RAIZ / "dados"

# Procura arquivos Excel
arquivos = list(PASTA_DADOS.glob("*.xlsx"))

if not arquivos:
    print("\nERRO: Nenhum arquivo Excel encontrado na pasta 'dados'.")
    exit()

arquivo = arquivos[0]

print(f"\nArquivo encontrado:")
print(f"   {arquivo.name}")

print("\nLendo planilha...")

df = pd.read_excel(arquivo)

print("\nLeitura concluída com sucesso!")

print(f"\nLinhas : {len(df):,}")
print(f"Colunas: {len(df.columns)}")

print("\nCabeçalhos encontrados:\n")

for coluna in df.columns:
    print(f" - {coluna}")

print("\nProcessamento finalizado.")