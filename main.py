from publicacao import *

livro1 = Livro('978-85-3593-031-3.', 'Ensaio Sobre a Cegueira', 'José Saramago', 1995)
livro2 = Livro('978-85-2505-224-7.', 'Fahrenheit', 'Ray Bradbury', 1953)
revista1 = Revista(2015, 'Vogue On Christian Dior', 'Charlotte Sinclair', '2015')
revista2 = Revista(2025, 'DAZED: Oruam', 'Pedro Nepolinário', '2025')
livro3 = Livro('978-85-3253-078-3.', 'Harry Potter e a Pedra Filosofal', 'J.K Rowling', 1997)
livro4 = Livro('978-85-7283-902-0.', 'Manifesto do Partido Comunista', 'Karl Marx & Friedrich Engels', 1848)
livro5 = Livro('978-85-5651-078-5.', 'A Guerra dos Tronos: As Crônicas de Fogo e Gêlo', 'George R. R. Martin', 1996)
manga1 = Manga(1, 'Vagabond', 'Takehiko Inoue', 1998)
manga2 = Manga(1, 'One Piece vol.1', 'Eiichiro Oda', 1997)
manga3 = Manga(2, 'Hajime No Ippo', 'George Morikawa', 1989)

minha_biblioteca = Biblioteca('Biblioteca de Oluisdev')

#add obra
minha_biblioteca.adicionar_publicacao(manga1)
minha_biblioteca.adicionar_publicacao(livro1)
minha_biblioteca.adicionar_publicacao(revista1)
minha_biblioteca.adicionar_publicacao(livro2)
minha_biblioteca.adicionar_publicacao(livro3)
minha_biblioteca.adicionar_publicacao(manga2)
minha_biblioteca.adicionar_publicacao(manga3)
minha_biblioteca.adicionar_publicacao(livro5)
minha_biblioteca.adicionar_publicacao(revista2)
minha_biblioteca.adicionar_publicacao(livro4)

#Listar obras
minha_biblioteca.listar_publicacoes()

#Buscar por obras de autor
minha_biblioteca.buscar_por_autor('oda')
minha_biblioteca.buscar_por_autor('marx')

#Deletar da biblioteca
minha_biblioteca.remover_publicacao_por_titulo('fahrenheit')
