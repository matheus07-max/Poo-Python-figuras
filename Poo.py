import turtle

class Figura:
    def __init__(self, cor="black"):
        self.cor = cor

    def desenhar(self):
        pass


class Quadrado(Figura):
    def __init__(self, tamanho, posicao, cor="black"):
        super().__init__(cor)
        self.tamanho = tamanho
        self.posicao = posicao

    def desenhar(self):
        turtle.penup()
        turtle.goto(self.posicao)  
        turtle.pendown()
        turtle.color(self.cor)
        for _ in range(4):
            turtle.forward(self.tamanho)
            turtle.right(90)


class Triangulo(Figura):
    def __init__(self, tamanho, posicao, cor="black"):
        super().__init__(cor)
        self.tamanho = tamanho
        self.posicao = posicao

    def desenhar(self):
        turtle.penup()
        turtle.goto(self.posicao)  
        turtle.pendown()
        turtle.color(self.cor)
        for _ in range(3):
            turtle.forward(self.tamanho)
            turtle.left(120)


class Circulo(Figura):
    def __init__(self, tamanho, posicao, cor="black"):
        super().__init__(cor)
        self.tamanho = tamanho
        self.posicao = posicao

    def desenhar(self):
        turtle.penup()
        turtle.goto(self.posicao) 
        turtle.pendown()
        turtle.color(self.cor)
        turtle.circle(self.tamanho)


class Hexagono(Figura):
    def __init__(self, tamanho, posicao, cor="black"):
        super().__init__(cor)
        self.tamanho = tamanho
        self.posicao = posicao

    def desenhar(self):
        turtle.penup()
        turtle.goto(self.posicao)  
        turtle.pendown()
        turtle.color(self.cor)
        for _ in range(6):
            turtle.forward(self.tamanho)
            turtle.left(60)



turtle.speed(3)


q = Quadrado(100, (0, 0), "blue")
q.desenhar()

t = Triangulo(100, (200, 0), "red")
t.desenhar()

c = Circulo(50, (-200, -100), "green")
c.desenhar()

h = Hexagono(60, (100, 100), "purple")
h.desenhar()


turtle.done()
