# Dicionários
pessoa_vazio ={} # Dicionário vazio
pessoa = {}
pessoa['Nome'] = 'João'
pessoa['Idade'] = 25
pessoa['Cidade'] = 'Niterói'
print(pessoa)

#Acessando valor da chave no dicionário
print(pessoa['Cidade'])
# # Alterando valor da chave
pessoa['Idade'] = 26
print(pessoa)
# # Adicionando chave
pessoa['Profissão'] = 'Programador'
print(pessoa)
# Deletando uma chave
del pessoa['Cidade']
print(pessoa)
