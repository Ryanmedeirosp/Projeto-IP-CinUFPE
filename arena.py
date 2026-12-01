"""A mesma matriz de paredes da versão Odisseia, sem imagem de fundo."""
import random
from pathlib import Path
import pygame
from settings import *

CAMINHO_MAPA = Path(__file__).resolve().parent / 'assets' / 'maps' / 'arena.txt'
MATRIZ_MAPA = CAMINHO_MAPA.read_text(encoding='utf-8').splitlines()


class Arena:
    def __init__(self):
        if len(MATRIZ_MAPA) != LINHAS or any(len(linha) != COLUNAS or set(linha) - {'#', '.'} for linha in MATRIZ_MAPA):
            raise ValueError('Matriz da arena inválida')
        self.paredes = []
        self.chao = []
        self.retangulo = pygame.Rect(ARENA_X, ARENA_Y, COLUNAS * TAMANHO_CELULA, LINHAS * TAMANHO_CELULA)
        for y, linha in enumerate(MATRIZ_MAPA):
            for x, celula in enumerate(linha):
                retangulo = pygame.Rect(ARENA_X + x * TAMANHO_CELULA, ARENA_Y + y * TAMANHO_CELULA, TAMANHO_CELULA, TAMANHO_CELULA)
                if celula == '#':
                    self.paredes.append(retangulo)
                else:
                    self.chao.append(retangulo.center)
        self.posicoes_iniciais = [self.tile_center(1, 7), self.tile_center(23, 7)]

    def tile_center(self, x, y):
        return ARENA_X + x * TAMANHO_CELULA + TAMANHO_CELULA // 2, ARENA_Y + y * TAMANHO_CELULA + TAMANHO_CELULA // 2

    def collides(self, retangulo):
        return not self.retangulo.contains(retangulo) or retangulo.collidelist(self.paredes) != -1

    def free_position(self, jogadores, itens):
        ocupadas = [pygame.Vector2(objeto.retangulo.center) for objeto in jogadores + itens]
        opcoes = [posicao for posicao in self.chao if all(pygame.Vector2(posicao).distance_to(posicao_ocupada) >= 36 for posicao_ocupada in ocupadas)]
        return random.choice(opcoes) if opcoes else None

    def draw(self, superficie):
        pygame.draw.rect(superficie, COR_CHAO, self.retangulo)
        for parede in self.paredes:
            pygame.draw.rect(superficie, COR_PAREDE, parede)
            pygame.draw.rect(superficie, (93, 98, 108), parede, 1)
