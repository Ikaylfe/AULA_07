# titulo, autor, ano_de_publicacao, genero, numero_de_pags

livros= [] #Lista vazia
for i in range (2):
    print(f'\n----Livro{i+1}----')


    livro = {} # Dicionário
    livro['tilulo'] = input('Nome do Livro')
    livro['autor'] = input('Autor do Livro:')
    livro['ano_de_publicacao'] = int(input('Ano de publicação:'))
    livro['genero'] = input('Gênero do Livro:')
    livro['numero_de_pags'] = int(input('Número de páginas: '))
   
    
    livros.append(livro)
    print('\nLivro cadastrado com sucesso!')

#mostrando
print('\n MOSTRANDO LIVROS A PARTIR 2020')
for l in livros:
    if l ['ano_de_publicacao'] >= 2020:
        # print(l)
        print(f'Nome do Livro: {l['tilulo']}')
        print(f'Ano de publicação: {l['ano_de_publicacao']}')


#mostrando 2


# print(livros)
