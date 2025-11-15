# ============================================================
# ARA0066 – Paradigmas de Linguagens de Programação em Python
# Trabalho Avaliativo: Sistema de Biblioteca (POO)
# Professor: Fausto Feitosa
# Aluno: Luis Alberto Cruz Batista
# Matrícula: 202502799454
# Versão do Python: 3.13.6
# ============================================================

class Publicacao:
    def __init__(self, titulo, autor, ano_publicacao):
        self.titulo = titulo
        self.autor = autor
        self.ano_publicacao = int(ano_publicacao)

    def exibir_info(self):
        print(f'\nLivro: {self.titulo} - {self.autor}. Publicação: {self.ano_publicacao}')


class Livro(Publicacao):

    def __init__(self, isbn, titulo, autor, ano_publicacao):
        super().__init__(titulo, autor, ano_publicacao)
        self.isbn = isbn

    def exibir_info(self):
        print(f'\n[ ISBN: {self.isbn}\nLivro: {self.titulo} - {self.autor}. Publicação: {self.ano_publicacao} ]')


class Revista(Publicacao):

    def __init__(self, edicao, titulo, autor, ano_publicacao):
        super().__init__(titulo, autor, ano_publicacao)
        self.edicao = int(edicao)

    def exibir_info(self):
        print(f'\n[ EDIÇÃ0: {self.edicao}\nRevista: {self.titulo} - {self.autor}. Publicação: {self.ano_publicacao} ]')


class Manga(Publicacao):  # Mangá é um quadrinho japonês com arte monocromática
    def __init__(self, volume, titulo, autor, ano_publicacao):
        super().__init__(titulo, autor, ano_publicacao)
        self.volume = int(volume) # Atributo extra de volume criado

    def exibir_info(self):
        print(
            f'\n[ VOLUME: {self.volume}\nMangá: {self.titulo} - {self.autor}. Publicação: {self.ano_publicacao} ]')


class Biblioteca:
    def __init__(self, nome):
        self.nome = nome
        self.publicacoes = []
        print(f'\n📚 Bem vindos à {self.nome}!\n')

    def adicionar_publicacao(self, pub):
        if isinstance(pub, Publicacao):  # 'isinstance' adiciona instâncias da classe Publicação na Biblioteca
            self.publicacoes.append(pub)
            print(f'✅-> "{pub.titulo}" foi adicionado.')
        else:
            print(f'> Erro: Apenas objetos do tipo Publicacao {type(pub)} podem ser registrados')

    def remover_publicacao_por_titulo(self, titulo):
        deleta_pub = 0  # publicação a ser removida
        for pub in self.publicacoes:  # a variável pub ira percorrer a lista de publicações
            if titulo.lower() == pub.titulo.lower():
                deleta_pub = pub
                break

        if deleta_pub:
            self.publicacoes.remove(deleta_pub)
            print(f'\n❌-> "{titulo}" foi removido da {self.nome}.')
            print(f'Restam {len(self.publicacoes)} livros.')
        else:
            print(f'Publicação com o título {titulo} não foi encontrada.')

    def listar_publicacoes(self):
        print(f'\n📃 Lista de publicados na biblioteca: {len(self.publicacoes)}.')
        if not self.publicacoes:
            print(f'\nA biblioteca está vazia!')
            return

        for pub in self.publicacoes:
            pub.exibir_info()
        print(
            '----------------------------------------------------------------------------------------------------------------------------------')

    def buscar_por_autor(self, autor):
        print(f'\n🔍 Buscando autor: "{autor}" ...')
        encontrado = []
        for pub in self.publicacoes:
            if autor.lower() in pub.autor.lower():
                encontrado.append(pub)

        if not encontrado:
            print(f'Nenhuma obra do autor {autor} encontrada.')
        else:
            print(f'{len(encontrado)} obra(s) de "{autor}" encontrada(s): ')
            for pub in encontrado:
                pub.exibir_info()
