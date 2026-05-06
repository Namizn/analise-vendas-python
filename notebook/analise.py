import pandas as pd
import matplotlib.pyplot as plt

# carregar dados
df = pd.read_csv('../data/vendas.csv')

# mostrar dados
print(df.head())

# limpar dados
df = df.dropna()

# converter data
df['data'] = pd.to_datetime(df['data'])

# total de vendas
total = df['valor'].sum()
print("Total:", total)

# vendas por categoria
grupo = df.groupby('categoria')['valor'].sum()
print(grupo)

# gráfico
grupo.plot(kind='bar')
plt.title('Vendas por Categoria')
plt.xlabel('Categoria')
plt.ylabel('Valor')
plt.show()
