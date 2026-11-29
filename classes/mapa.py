# classes/mapa.py
# Dono: Ryan
# Arena: obstáculos e posições.


class Mapa:
    def __init__(self):
        self.obstaculos = []          # lista de pygame.Rect
        self.pontos_surgimento = []   # posições onde itens podem surgir
        self.inicios = []             # posições iniciais dos dois jogadores

    def linha_livre(self, a, b):
        """True se o segmento de a até b não atravessa nenhum obstáculo."""
        return True

    def draw(self, tela):
        pass
