import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.dates as mdates

# Configuração de estilo dos gráficos
plt.style.use('seaborn-v0_8-whitegrid')

# Nome do arquivo a ser lido
# CORREÇÃO: Usando o nome do novo arquivo
NOME_ARQUIVO = 'pedidos_sabores_da_capital.csv'

try:
    df = pd.read_csv(NOME_ARQUIVO)
    print('Dados do restaurante carregados com sucesso.')
except FileNotFoundError:
    print(f'Erro: Arquivo "{NOME_ARQUIVO}" não encontrado. Execute o script de geração de dados primeiro.')
    exit()

# Conversão de tipos e criação de colunas úteis
# CORREÇÃO: Usando a coluna 'Data_Pedido'
df['Data'] = pd.to_datetime(df['Data_Pedido'])
# CORREÇÃO: Usando 'Preco_Unitario' e 'Quantidade' para o total
df['Preco_Total'] = df['Preco_Unitario'] * df['Quantidade']
df['AnoMes'] = df['Data'].dt.to_period('M')

# --- Aba de Análise 1: Vendas Mensais e Horários de Pico ---
print('\n--- ABA 1: Análise de Vendas e Fluxo ---')
# Vendas mensais
vendas_mensais = df.groupby('AnoMes')['Preco_Total'].sum()
plt.figure(figsize=(12, 6))
vendas_mensais.plot(kind='line', marker='o', color='darkgreen')
plt.title('Vendas Totais Mensais', fontsize=16)
plt.xlabel('Mês', fontsize=12)
plt.ylabel('Total de Vendas (R$)', fontsize=12)
plt.show()

# Horários de pico
# CORREÇÃO: Usando a coluna 'Hora_Pedido'
df['Hora_str'] = df['Hora_Pedido'].str.split(':').str[0].astype(int)
horarios_pico = df.groupby('Hora_str')['ID_Pedido'].count()
plt.figure(figsize=(12, 6))
horarios_pico.plot(kind='bar', color='salmon')
plt.title('Número de Pedidos por Hora', fontsize=16)
plt.xlabel('Hora do Dia', fontsize=12)
plt.ylabel('Total de Pedidos', fontsize=12)
plt.xticks(rotation=0)
plt.show()

# --- Aba de Análise 2: Produtos e Categorias ---
print('\n--- ABA 2: Análise de Produtos e Popularidade ---')
# Vendas por categoria
# CORREÇÃO: Usando a coluna 'Categoria_Item'
vendas_por_categoria = df.groupby('Categoria_Item')['Preco_Total'].sum().sort_values(ascending=False)
plt.figure(figsize=(10, 6))
vendas_por_categoria.plot(kind='bar', color='royalblue')
plt.title('Vendas por Categoria', fontsize=16)
plt.xlabel('Categoria', fontsize=12)
plt.ylabel('Total de Vendas (R$)', fontsize=12)
plt.xticks(rotation=45)
plt.show()

# Itens mais vendidos
# CORREÇÃO: Usando a coluna 'Item'
itens_mais_vendidos = df.groupby('Item')['Quantidade'].sum().sort_values(ascending=False).head(10)
print('\nTop 10 Itens Mais Vendidos (em quantidade):')
print(itens_mais_vendidos)

# --- Aba de Análise 3: Satisfação do Cliente ---
print('\n--- ABA 3: Análise de Satisfação e Avaliações ---')
# Distribuição das avaliações
distribuicao_avaliacoes = df['Avaliacao_Cliente'].value_counts().sort_index()
plt.figure(figsize=(8, 5))
distribuicao_avaliacoes.plot(kind='bar', color='purple')
plt.title('Distribuição das Avaliações dos Clientes', fontsize=16)
plt.xlabel('Avaliação (1-5 Estrelas)', fontsize=12)
plt.ylabel('Número de Avaliações', fontsize=12)
plt.xticks(rotation=0)
plt.show()

# Avaliação média por categoria
# CORREÇÃO: Usando a coluna 'Categoria_Item'
media_avaliacao_categoria = df.groupby('Categoria_Item')['Avaliacao_Cliente'].mean().sort_values(ascending=False)
print('\nAvaliação Média por Categoria de Produto:')
print(media_avaliacao_categoria)

print('\nAnálises concluídas e gráficos gerados com sucesso.')