import time
filmes = ['Gente Grande', 'Viuva Negra','O show de Truman']
opcao = 0
#hello
print('Olá, seja bem vindo(a) a Locadora Bella!')
print ('')
print('Estamos redirecionando você, aguarde...')
print ('')
time.sleep(2)

while opcao != 7:
    print('')
    print('LOCADORA BELLA!')
    print('')
    print('1- Listar todos os filmes:')
    print('2- Adicionar filme:')
    print('3- Pesquisar filme:')
    print('4- Remover filme:')
    print('5- Quantidade de filmes:')
    print('6- Substituir filme:')
    print('7- Sair')
    print('')

    opcao = int(input('Digite a opção que você deseja: '))
    if opcao == 1 and len(filmes) == 0:
        print('Não existem filmes')
    elif opcao == 1 and len(filmes) > 0:
        print('')
        print('Lista de filmes:')
        print('')
        for item in filmes:
            print('-', item)

    elif opcao == 2:
        novo_filme = input("Digite o nome do filme: ")
        filmes.append(novo_filme)

        print('')
        print('Filme adicionado com sucesso!')

    elif opcao == 3:
        codigo = int(input("Digite o codigo do filme: "))
        if codigo >=1 and codigo <= len(filmes):
            filmes_pesquisado = filmes[codigo -1 ]
            print('')
            print('O filme pesquisado foi:', filmes_pesquisado)
        else:
            print('Código invalido')

    elif opcao == 4:
        codigo = int(input("Digite o codigo do filme: "))
        if codigo >= 1 and codigo <= len(filmes):
            filmes.pop(codigo-1)
            print('')
            print('Filme removido com sucesso!')
        else:
            print('Código invalido')

    elif opcao == 5:
        print( ' A quantidade de filmes que temos é:', len(filmes))

    elif opcao == 6:
        codigo = int(input("Digite o codigo do filme a ser substituido: "))
        if codigo >= 1 and codigo <= len(filmes):
            novo_filme = input("Digite o nome do filme novo: ")
            filmes[codigo-1] = novo_filme
            print('')
            print('Filme adicionado com sucesso!')
        else:
            print('Códido invalido')

    elif opcao == 7:
        print('Obrigada por ter usado o nosso sistema, volte sempre!')

    else:
        print('Código inválido, tente novamente')
