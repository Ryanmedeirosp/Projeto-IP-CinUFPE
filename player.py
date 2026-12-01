"""Uma classe Player representa os dois jogadores; sem sprites de imagem."""
import pygame
from settings import TAMANHO_JOGADOR, VELOCIDADE_JOGADOR


class Player:
    def __init__(self, numero, posicao, cor, controles, direcao):
        self.numero = numero
        self.cor = cor
        self.controles = controles
        self.posicao = pygame.Vector2(posicao)
        self.retangulo = pygame.Rect(0, 0, TAMANHO_JOGADOR, TAMANHO_JOGADOR)
        self.retangulo.center = posicao
        self.direcao = pygame.Vector2(direcao)
        self.contadores = {'moeda': 0, 'espada': 0, 'arco': 0}

    def update(self, delta_tempo, teclas, arena):
        controles = self.controles
        movimento = pygame.Vector2(int(teclas[controles['direita']]) - int(teclas[controles['esquerda']]),
                              int(teclas[controles['baixo']]) - int(teclas[controles['cima']]))
        if movimento.length_squared() == 0:
            return
        movimento = movimento.normalize()  # evita velocidade maior na diagonal
        self.direcao = movimento
        # Testar separadamente X e Y permite deslizar pelas paredes.
        x_anterior = self.posicao.x
        self.posicao.x += movimento.x * VELOCIDADE_JOGADOR * delta_tempo
        self.retangulo.centerx = round(self.posicao.x)
        if arena.collides(self.retangulo):
            self.posicao.x = x_anterior
            self.retangulo.centerx = round(x_anterior)
        y_anterior = self.posicao.y
        self.posicao.y += movimento.y * VELOCIDADE_JOGADOR * delta_tempo
        self.retangulo.centery = round(self.posicao.y)
        if arena.collides(self.retangulo):
            self.posicao.y = y_anterior
            self.retangulo.centery = round(y_anterior)

    def collect(self, tipo):
        # Neste checkpoint, armas são apenas itens de teste, sem inventário.
        self.contadores[tipo] += 1
        return True

    def draw(self, superficie):
        pygame.draw.rect(superficie, self.cor, self.retangulo)
