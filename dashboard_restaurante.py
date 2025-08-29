import pandas as pd
import matplotlib.pyplot as plt
import streamlit as st

# Nome do arquivo de dados
# CORREÇÃO: Usando o nome do novo arquivo
NOME_ARQUIVO = 'pedidos_sabores_da_capital.csv'

# Carregando os dados
try:
    df = pd.read_csv(NOME_ARQUIVO)
    # CORREÇÃO: Usando a coluna 'Data_Pedido'
    df['Data'] = pd.to_datetime(df['Data_Pedido'])
    # CORREÇÃO: Usando 'Preco_Unitario' para o cálculo do total
    df['Preco_Total'] = df['Preco_Unitario'] * df['Quantidade']
except FileNotFoundError:
    st.error(f'Erro: Arquivo "{NOME_ARQUIVO}" não encontrado. Execute o script de geração de dados primeiro.')
    st.stop() # Interrompe a execução do script

# --- Configuração do Streamlit ---
st.set_page_config(layout="wide") # Otimiza o uso da tela
st.title('Painel de Análise do Restaurante "Sabores da Capital"')

# Criação do menu lateral com os botões
st.sidebar.title('Menu de Análises')
analise_escolhida = st.sidebar.radio(
    'Escolha a análise que deseja ver:',
    ('Vendas e Fluxo', 'Produtos e Popularidade', 'Satisfação do Cliente')
)

# --- Seção de Vendas e Fluxo (aba 1) ---
if analise_escolhida == 'Vendas e Fluxo':
    st.header('Vendas e Fluxo de Clientes')

    # Gráfico 1: Vendas diárias
    vendas_diarias = df.groupby(df['Data'].dt.date)['Preco_Total'].sum()
    st.subheader('Vendas Diárias')
    fig1, ax1 = plt.subplots(figsize=(10, 5))
    vendas_diarias.plot(kind='line', ax=ax1, color='darkgreen', marker='o', markersize=3)
    ax1.set_xlabel('Data')
    ax1.set_ylabel('Total de Vendas (R$)')
    ax1.grid(True)
    st.pyplot(fig1)

    # Gráfico 2: Número de clientes diários
    clientes_diarios = df.groupby(df['Data'].dt.date)['ID_Cliente'].nunique()
    st.subheader('Número de Clientes Diários')
    fig2, ax2 = plt.subplots(figsize=(10, 5))
    clientes_diarios.plot(kind='line', ax=ax2, color='royalblue', marker='o', markersize=3)
    ax2.set_xlabel('Data')
    ax2.set_ylabel('Número de Clientes')
    ax2.grid(True)
    st.pyplot(fig2)

# --- Seção de Produtos e Popularidade (aba 2) ---
elif analise_escolhida == 'Produtos e Popularidade':
    st.header('Produtos e Popularidade')

    # Gráfico 1: Top 10 itens mais vendidos
    # CORREÇÃO: Usando a coluna 'Item'
    itens_mais_vendidos = df.groupby('Item')['Quantidade'].sum().sort_values(ascending=False).head(10)
    st.subheader('Top 10 Itens Mais Vendidos')
    fig3, ax3 = plt.subplots(figsize=(10, 6))
    itens_mais_vendidos.plot(kind='bar', ax=ax3, color='orange')
    ax3.set_xlabel('Item do Menu')
    ax3.set_ylabel('Quantidade Vendida')
    ax3.set_xticklabels(ax3.get_xticklabels(), rotation=45, ha='right')
    st.pyplot(fig3)

    # Gráfico 2: Vendas por tipo de pagamento
    vendas_por_pagamento = df.groupby('Tipo_Pagamento')['Preco_Total'].sum().sort_values(ascending=False)
    st.subheader('Vendas por Tipo de Pagamento')
    fig4, ax4 = plt.subplots(figsize=(10, 6))
    vendas_por_pagamento.plot(kind='pie', autopct='%1.1f%%', ax=ax4, startangle=90, colors=plt.cm.Pastel1.colors)
    ax4.set_ylabel('')
    st.pyplot(fig4)

# --- Seção de Satisfação do Cliente (aba 3) ---
elif analise_escolhida == 'Satisfação do Cliente':
    st.header('Satisfação do Cliente')

    # Gráfico 1: Distribuição das avaliações
    distribuicao_avaliacoes = df['Avaliacao_Cliente'].value_counts().sort_index()
    st.subheader('Distribuição das Avaliações')
    fig5, ax5 = plt.subplots(figsize=(8, 5))
    distribuicao_avaliacoes.plot(kind='bar', ax=ax5, color='purple')
    ax5.set_xlabel('Avaliação (1-5 Estrelas)')
    ax5.set_ylabel('Número de Avaliações')
    st.pyplot(fig5)
    
    # Gráfico 2: Média de avaliação por categoria
    # CORREÇÃO: Usando a coluna 'Categoria_Item'
    media_avaliacao_categoria = df.groupby('Categoria_Item')['Avaliacao_Cliente'].mean().sort_values(ascending=False)
    st.subheader('Avaliação Média por Categoria de Produto')
    st.bar_chart(media_avaliacao_categoria)