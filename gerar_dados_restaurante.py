import csv
import random
from faker import Faker
from datetime import datetime, timedelta

# Inicializa o Faker
fake = Faker('pt_BR')

# Nome do arquivo de saída
NOME_ARQUIVO = 'pedidos_sabores_da_capital.csv'

# Parâmetros de geração
NUM_PEDIDOS = 300000
DATA_INICIAL = datetime.now() - timedelta(days=180)

# Itens, categorias e preços
ITENS = {
    'Prato Principal': {'Filé de Salmão': 85.00, 'Risoto de Funghi': 65.00, 'Tornedor ao Molho Madeira': 95.00, 'Nhoque de Batata Doce': 55.00},
    'Bebida': {'Água Mineral': 5.50, 'Refrigerante Lata': 7.00, 'Suco de Laranja': 12.00, 'Cerveja Artesanal': 25.00},
    'Sobremesa': {'Petit Gateau': 28.00, 'Pudim de Leite': 20.00, 'Torta Holandesa': 25.00},
    'Entrada': {'Bruschetta de Tomate': 35.00, 'Pastel de Queijo': 28.00}
}

# Tipos de pagamento e avaliações
TIPOS_PAGAMENTO = ['Cartão de Crédito', 'Débito', 'Pix', 'Dinheiro']
AVALIACOES = [1, 2, 3, 4, 5]

print(f"Gerando {NUM_PEDIDOS} registros para o arquivo '{NOME_ARQUIVO}'...")

with open(NOME_ARQUIVO, 'w', newline='', encoding='utf-8') as arquivo:
    writer = csv.writer(arquivo)
    writer.writerow([
        'ID_Pedido', 'Data_Pedido', 'Hora_Pedido', 'Item', 'Categoria_Item', 
        'Preco_Unitario', 'Quantidade', 'ID_Cliente', 'Tipo_Pagamento', 'Avaliacao_Cliente'
    ])

    for i in range(1, NUM_PEDIDOS + 1):
        # Geração de dados de pedido
        categoria = random.choice(list(ITENS.keys()))
        item = random.choice(list(ITENS[categoria].keys()))
        preco = ITENS[categoria][item]
        quantidade = random.randint(1, 4)
        
        # Geração de data e hora
        data = fake.date_between(start_date=DATA_INICIAL, end_date='today')
        hora = fake.time()
        
        # Geração de informações do cliente
        id_cliente = fake.uuid4()
        tipo_pagamento = random.choice(TIPOS_PAGAMENTO)
        
        # Avaliação com viés para notas altas
        avaliacao = random.choices(AVALIACOES, weights=[5, 10, 20, 30, 35], k=1)[0]
        
        writer.writerow([
            i, data, hora, item, categoria, preco, 
            quantidade, id_cliente, tipo_pagamento, avaliacao
        ])

print(f"Arquivo '{NOME_ARQUIVO}' gerado com sucesso!")