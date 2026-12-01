"""Execute python main.py. A arena abre diretamente, sem menu."""
import pygame
from settings import LARGURA, ALTURA, FPS
from game import Game


class App:
    def __init__(self):
        pygame.display.init()
        pygame.font.init()
        pygame.display.set_caption("AssaCin's Creed - Checkpoint 1")
        self.janela = pygame.display.set_mode((LARGURA, ALTURA))
        self.relogio = pygame.time.Clock()
        self.fontes = {'pequena': pygame.font.Font(None, 24), 'media': pygame.font.Font(None, 32)}
        self.jogo = Game(self.fontes)
        self.executando = True

    def run(self):
        while self.executando:
            delta_tempo = min(self.relogio.tick(FPS) / 1000, 0.05)
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.executando = False
                elif evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_ESCAPE:
                        self.executando = False
                    elif evento.key == pygame.K_r:
                        self.jogo = Game(self.fontes)
            if not self.executando:
                break
            self.jogo.update(delta_tempo, pygame.key.get_pressed())
            self.jogo.draw(self.janela)
            pygame.display.flip()
        pygame.quit()


if __name__ == '__main__':
    App().run()
