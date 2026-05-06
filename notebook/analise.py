import pandas as pd
import matplotlib.pyplot as plt
import os

base_dir = os.path.dirname(__file__)
caminho = os.path.join(base_dir, '..', 'data', 'vendas.csv')

if not os.path.exists(caminho):
    print("Arquivo não encontrado:", caminho)
    exit()

df = pd.read_csv(caminho)

df = df.dropna()
df['data'] = pd.to_datetime(df['data'])
df['valor'] = pd.to_numeric(df['valor'], errors='coerce')

grupo = df.groupby('categoria')['valor'].sum().sort_values(ascending=False)

grupo.plot(kind='bar')
plt.title('Vendas por Categoria')
plt.xlabel('Categoria')
plt.ylabel('Valor')
plt.xticks(rotation=45)
plt.tight_layout()

saida = os.path.join(base_dir, '..', 'grafico_vendas.png')
plt.savefig(saida)

print("Gráfico salvo em:", saida)

plt.show()
