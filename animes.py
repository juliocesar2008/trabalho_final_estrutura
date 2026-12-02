class VetorAnimes:
    def __init__(self, capacidade):
        self.ultima_posicao = -1
        self.__capacidade = capacidade
        self.animes = ['']*capacidade

    def inserir_valor(self, anime):
        if self.ultima_posicao == self.__capacidade - 1:
            print('Sua lista está cheia!')
        else:
            self.ultima_posicao += 1
            self.animes[self.ultima_posicao] = anime

    def imprimir(self):
        if self.ultima_posicao == -1:
            print('Sua lista está vazia!')
        else:
            for i in range(self.ultima_posicao + 1):
                print(i, '-', self.animes[i])

    def pesquisar(self, anime):
        for i in range(self.ultima_posicao + 1):
            if anime == self.animes[i]:
                return i
        return -1

    def excluir(self, anime):
        posicao = self.pesquisar(anime)

        if posicao == -1:
            return -1
        else:
            for i in range(posicao, self.ultima_posicao):
                self.animes[i] = self.animes[i + 1]
            self.ultima_posicao = self.ultima_posicao - 1


def bubble_sort(animes):
    n = len(animes)
    rodou = 0

    for i in range(n):
        for j in range(0, n - i - 1):
            rodou += 1
            if animes[j] > animes[j + 1]:
                temp = animes[j]
                animes[j] = animes[j + 1]
                animes[j + 1] = temp
    print(f'O bubble sort rodou {rodou} vezes até organizar tudo')
    return animes

def particao(animes, inicio, final):
    pivo = animes[final]
    i = inicio - 1

    for j in range(inicio, final):
        if animes[j] <= pivo:
            i += 1
            animes[i], animes[j] = animes[j], animes[i]
    animes[i + 1], animes[final] = animes[final], animes[i + 1]
    return i + 1


def quick_sort(animes, inicio, final):
    if inicio < final:
        posicao = particao(animes, inicio, final)

        #esquerda
        quick_sort(animes, inicio, posicao - 1)

        #direita
        quick_sort(animes, posicao + 1, final)
    return animes


def main():
    listaAnimes = VetorAnimes(100)

    while True:
        print('\nANIMES QUE VOCÊ JÁ VIU')
        print('1 - Inserir')
        print('2 - Mostrar')
        print('3 - Ordenar com Bubble Sort')
        print('4 - Ordenar com Quick Sort')
        print('5 - Sair')
        opcao = input('Escolha uma opção: ')

        if opcao == '1':
            anime = input('Nome do anime que você já assistiu: ')
            listaAnimes.inserir_valor(anime)
        elif opcao == '2':
            listaAnimes.imprimir()
        elif opcao == '3':
            animes = listaAnimes.animes[:listaAnimes.ultima_posicao + 1]
            bubble_sort(animes)
            listaAnimes.animes[:listaAnimes.ultima_posicao + 1] = animes
            listaAnimes.imprimir()
        elif opcao == '4':
            animes = listaAnimes.animes[:listaAnimes.ultima_posicao + 1]
            quick_sort(animes, 0, len(animes) - 1)
            listaAnimes.animes[:listaAnimes.ultima_posicao + 1] = animes
            listaAnimes.imprimir()
        elif opcao == '5':
            print('Obrigado, volte sempre!.')
            break
        else:
            print('Opção inválida. Escolha uma opção de 1 a 5.')

main()
