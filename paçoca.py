class Livro:
    def __init__(self, título, autor, numero_paginas):
        self.título = título
        self.autor = autor
        self.numero_paginas = numero_paginas
        self.pagina_atual = 0

    def abrir_livro(self):
        self.pagina_atual= 1
        print(f"O livro '{self.título}' foi aberto na página .1")

    def ler_páginas(self,quantidade):
        
        
        
