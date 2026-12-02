#sempre que a gnt iniciar o programa livros.py em outra maquina tem que baixar o pip install networkx martplotlib para instalar as bibliotecas que não estão no python
#python -m pip install networkx matplotlib  <--- pelo cmd ta
#python livros.py <---- pelo cmd ta

import networkx as nx
import matplotlib.pyplot as plt

grafo = {
    'Percy Jackson': ['Harry Potter', 'Alice no País das Maravilhas', 'O Senhor dos Anéis', 'Instrumentos Mortais'],
    'Harry Potter': ['Percy Jackson', 'Alice no País das Maravilhas', 'O Senhor dos Anéis', 'Instrumentos Mortais'],
    'Alice no País das Maravilhas': ['Percy Jackson', 'Harry Potter', 'O Senhor dos Anéis', 'Instrumentos Mortais'],
    'O Senhor dos Anéis': ['Percy Jackson', 'Harry Potter', 'Alice no País das Maravilhas', 'Instrumentos Mortais'],
    'Instrumentos Mortais': ['Percy Jackson', 'Harry Potter', 'Alice no País das Maravilhas', 'O Senhor dos Anéis'],

    'Jogos Vorazes': ['Divergente', 'Maze Runner'],
    'Divergente': ['Jogos Vorazes', 'Maze Runner'],
    'Maze Runner': ['Jogos Vorazes', 'Divergente'],

    'É Assim que Acaba': ['Amor e Gelato', 'A Culpa é das Estrelas', 'A Hipótese do Amor', 'A Cinco Passos de Você'],
    'Amor e Gelato': ['É Assim que Acaba', 'A Culpa é das Estrelas', 'A Hipótese do Amor', 'A Cinco Passos de Você'],
    'A Culpa é das Estrelas': ['É Assim que Acaba', 'Amor e Gelato', 'A Hipótese do Amor', 'A Cinco Passos de Você'],
    'A Hipótese do Amor': ['É Assim que Acaba', 'Amor e Gelato', 'A Culpa é das Estrelas', 'A Cinco Passos de Você'],
    'A Cinco Passos de Você': ['É Assim que Acaba', 'Amor e Gelato', 'A Culpa é das Estrelas', 'A Hipótese do Amor'],

    'Quarta Asa': ['Corte de Espinhos e Rosas'],
    'Corte de Espinhos e Rosas': ['Quarta Asa']
}

generos = {
    'Percy Jackson': 'Fantasia',
    'Harry Potter': 'Fantasia',
    'Alice no País das Maravilhas': 'Fantasia',
    'O Senhor dos Anéis': 'Fantasia',
    'Instrumentos Mortais': 'Fantasia',

    'Jogos Vorazes': 'Distopia',
    'Divergente': 'Distopia',
    'Maze Runner': 'Distopia',

    'É Assim que Acaba': 'Romance',
    'Amor e Gelato': 'Romance',
    'A Culpa é das Estrelas': 'Romance',
    'A Hipótese do Amor': 'Romance',
    'A Cinco Passos de Você': 'Romance',

    'Quarta Asa': 'Romantasia',
    'Corte de Espinhos e Rosas': 'Romantasia'
}

visitados = []


def busca_p(grafo, livro):
    visitados.append(livro)
    print(livro)

    for vizinho in grafo[livro]:
        if vizinho not in visitados:
            busca_p(grafo, vizinho)


while True:
    print('\nRECOMENDAÇÃO DE LIVROS POR GÊNERO')
    print('1 - Mostrar livros')
    print('2 - Mostrar grafo')
    print('3 - Recomendar livros')
    print('4 - Sair')
    print('5 - Cadastrar livro')
    opcao = input('Escolha uma opção: ')

    if opcao == '1':
        for livro in grafo:
            print(livro)

    elif opcao == '2':
        G = nx.Graph(grafo)
        nx.draw(
            G,
            with_labels=True,
            node_color='lightblue',
            node_size=2000,
            font_size=15
        )
        plt.show()

    elif opcao == '3':
        visitados.clear()
        livro = input('Digite o título de um livro cadastrado que você goste: ')

        if livro in grafo:
            print('Livros do mesmo gênero de', livro, 'que você pode gostar:')

            for vizinho in grafo[livro]:
                if vizinho not in visitados:
                    busca_p(grafo, vizinho)
        else:
            print('Livro não encontrado, tente novamente ;).')

    elif opcao == '4':
        print('Obrigado, até logo!')
        break

    elif opcao == '5':
        livro = input('Digite o título do livro: ')
        genero = input('Digite o gênero do livro: ')

        if livro not in grafo:
            grafo[livro] = []
            generos[livro] = genero

            for nome in grafo:
                if nome != livro and generos[nome] == genero:
                    grafo[livro].append(nome)
                    grafo[nome].append(livro)

            print('Livro cadastrado junto dos livros do gênero', genero, '!')
        else:
            print('Esse livro já está cadastrado!')

    else:
        print('Opção inválida, tente novamente um número de 1 a 5.')
