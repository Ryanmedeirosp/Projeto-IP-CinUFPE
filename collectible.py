"""Coletáveis geométricos, geração aleatória e coleta por contato."""
import random
import pygame
from settings import *


class Collectible:
    def __init__(self, tipo, posicao):
        self.tipo = tipo
        self.retangulo = pygame.Rect(0, 0, 24, 24)
        self.retangulo.center = posicao

    def draw(self, superficie):
        x, y = self.retangulo.center
        if self.tipo == 'moeda':
            pygame.draw.circle(superficie, DOURADO, (x, y), 8)
        elif self.tipo == 'espada':
            pygame.draw.rect(superficie, PRATEADO, (x - 4, y - 11, 8, 22))
        else:
            pygame.draw.circle(superficie, MARROM, (x, y), 9)


class ItemManager:
    def __init__(self, arena, jogadores):
        self.arena = arena
        self.jogadores = jogadores
        self.itens = []
        self.tempo_moedas = 0.0
        self.tempo_armas = 0.0
        for _ in range(MOEDAS_INICIAIS):
            self.spawn('moeda')
        self.spawn('espada')
        self.spawn('arco')

    def spawn(self, tipo):
        posicao = self.arena.free_position(self.jogadores, self.itens)
        if posicao is not None:
            self.itens.append(Collectible(tipo, posicao))

    def update(self, delta_tempo):
        self.tempo_moedas += delta_tempo
        self.tempo_armas += delta_tempo
        if self.tempo_moedas >= INTERVALO_MOEDAS:
            self.tempo_moedas -= INTERVALO_MOEDAS
            if sum(item_atual.tipo == 'moeda' for item_atual in self.itens) < MAX_MOEDAS:
                self.spawn('moeda')
        if self.tempo_armas >= INTERVALO_ARMAS:
            self.tempo_armas -= INTERVALO_ARMAS
            if sum(item_atual.tipo != 'moeda' for item_atual in self.itens) < MAX_ARMAS:
                self.spawn(random.choice(('espada', 'arco')))
        for item in self.itens[:]:
            candidatos = [jogador_candidato for jogador_candidato in self.jogadores if jogador_candidato.retangulo.colliderect(item.retangulo)]
            if candidatos:
                # Se ambos encostarem, o mais próximo recebe o item.
                random.shuffle(candidatos)
                jogador = min(candidatos, key=lambda jogador_candidato: jogador_candidato.posicao.distance_squared_to(item.retangulo.center))
                if jogador.collect(item.tipo):
                    self.itens.remove(item)

    def draw(self, superficie):
        for item in self.itens:
            item.draw(superficie)
