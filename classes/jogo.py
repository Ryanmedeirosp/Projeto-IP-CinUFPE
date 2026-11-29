import pygame
from pygame.locals import *
from configuracao import LARGURA, ALTURA, FPS, TITULO_JOGO
from utils.assets import carregar_imagem
from .jogador import Jogador


class Jogo:
    def __init__(self):
        pygame.init()

        # Tela e fundo
        self.tela = pygame.display.set_mode((LARGURA, ALTURA))
        pygame.display.set_caption(TITULO_JOGO)
        self.fundo = carregar_imagem("fundo_teste.png", (LARGURA, ALTURA))
        self.clock = pygame.time.Clock()

        # Criação das sprites (só os jogadores por enquanto)
        self.jogador1 = Jogador((50, 50), (K_w, K_s, K_a, K_d))
        self.jogador2 = Jogador((560, 400), (K_UP, K_DOWN, K_LEFT, K_RIGHT))
        self.todas_as_sprites = pygame.sprite.Group()
        self.todas_as_sprites.add(self.jogador1, self.jogador2)

        self.rodando = True

    def eventos(self):
        for event in pygame.event.get():
            if event.type == QUIT:
                self.rodando = False

    def desenhar(self):
        self.tela.blit(self.fundo, (0, 0))
        self.todas_as_sprites.draw(self.tela)
        pygame.display.flip()

    def update(self, dt):
        self.todas_as_sprites.update(dt)

    def executar(self):
        while self.rodando:
            self.eventos()
            
            dt = self.clock.tick(FPS)
            
            if self.rodando:
                self.update(dt)
                self.desenhar()

            self.clock.tick(FPS)

        pygame.quit()