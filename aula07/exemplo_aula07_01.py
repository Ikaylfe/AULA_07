# Comando Listas
lst_vazia_meses= [] #  Lista vazia
lst_meses = ['Jan','Fev','Mar','Abr','Mai','Jun','Jul']

print(lst_meses[0]) # posição do índice -  primeiro elemento (0)
print(lst_meses[3]) # posição do índice -  quarto elemento  
print(lst_meses[-1]) # posição do índice -  ultimo elemento  (seguindo lógica inversa)
#print(lst_vazia_meses)
print(lst_meses)


# Fatiamento
print(lst_meses[:4]) # utilize os dois ponto (:) para limitar antes ou depois do índice citado.
print(lst_meses[4:]) # utilize os dois ponto (:) para limitar antes ou depois do índice citado.
print(lst_meses[1:4]) # utilize os dois ponto (:) para limitar o intervalo do índice citado.

# For em lista
# list_produto =['Notebook','Mouse', 'Teclado','Monitor']
# for p in list_produto: # para cada item na lista de produtos
#     print(p)


# list_equipes =['Flamento','Vasco', 'Fluminense','Botafogo']
# for e in list_equipes: # para cada item na lista de produtos
#     print(e)

for m in lst_meses: # para cada item na lista de meses
    print(m)