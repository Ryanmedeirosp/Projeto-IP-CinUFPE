"""Mapa fixo em tiles: # é parede; . é chão. A colisão segue a matriz.

A arte da arena é um PNG pronto (gerado por tools/generate_assets.py) e a
matriz de colisão fica em arena.txt. Os dois arquivos são alinhados tile a
tile, então o que o jogador vê é exatamente onde ele bate.
"""
import random
from pathlib import Path
import pygame
from settings import *

PASTA_MAPAS = Path(__file__).resolve().parent / 'assets' / 'maps'
CAMINHO_MAPA = PASTA_MAPAS / 'arena.txt'
CAMINHO_IMAGEM = PASTA_MAPAS / 'arena.png'
MATRIZ_MAPA = CAMINHO_MAPA.read_text(encoding='utf-8').splitlines()
DISTANCIA_MINIMA = 36  # px entre um item novo e jogadores/itens já no mapa


class Arena:
    def __init__(self, caminho_imagem=CAMINHO_IMAGEM):
        if len(MATRIZ_MAPA) != LINHAS or any(len(linha) != COLUNAS or set(linha) - {'#', '.'} for linha in MATRIZ_MAPA):
            raise ValueError('Matriz da arena inválida')
        self.imagem = pygame.image.load(str(caminho_imagem)).convert()
        if self.imagem.get_size() != (COLUNAS * TAMANHO_CELULA, LINHAS * TAMANHO_CELULA):
            raise ValueError('A imagem não corresponde às dimensões da matriz')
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

    def clear_line(self, inicio, fim):
        """True se o segmento de inicio até fim não atravessa nenhuma parede (usado pela mira do arco)."""
        a = (int(inicio[0]), int(inicio[1]))
        b = (int(fim[0]), int(fim[1]))
        return not any(parede.clipline(a, b) for parede in self.paredes)

    def free_position(self, jogadores, itens):
        ocupadas = [pygame.Vector2(objeto.retangulo.center) for objeto in list(jogadores) + list(itens)]
        opcoes = [posicao for posicao in self.chao
                  if all(pygame.Vector2(posicao).distance_to(ocupada) >= DISTANCIA_MINIMA for ocupada in ocupadas)]
        return random.choice(opcoes) if opcoes else None

    def draw(self, superficie):
        superficie.blit(self.imagem, (ARENA_X, ARENA_Y))
