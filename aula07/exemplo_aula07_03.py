# atividade de exemplo metas de vendas
META = 1000            # Constante
META_MINIMA= 700       # Constante

vendas = [] # lista de vendas
for v in range (3): # total de repetições
    venda=float(input('\nInsira o valor da venda: '))
    vendas.append(venda) # Adiciona item a lista _ ultima posição do índice

print(f'\nVendas registradas {vendas}')

for v in vendas:
    if v >= META:
        print(f'\nVenda de R$ {v} atingiu da Meta!')
    elif v >=META_MINIMA and v < META:
        print(f'\nVenda de R$ {v} próximo da Meta!')
    else:
        print(f'\nVenda de R$ {v} abaixo da Meta!')

print('\n Encerrando código...')