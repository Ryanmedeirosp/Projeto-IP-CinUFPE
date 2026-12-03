"""Carregamento e cache de sprites PNG. Nenhuma arte é desenhada em tempo real.

Cada arquivo é lido do disco uma única vez: chamadas seguintes com o mesmo
caminho devolvem a mesma Surface (lru_cache). Precisa de uma janela aberta,
porque convert_alpha() depende do formato da tela.
"""
from functools import lru_cache
from pathlib import Path
import pygame
from settings import CORES

PASTA_ASSETS = Path(__file__).resolve().parent / 'assets'


@lru_cache(maxsize=None)
def load_sprite(relativo):
    """Carrega assets/<relativo> com transparência e guarda no cache."""
    return pygame.image.load(str(PASTA_ASSETS / relativo)).convert_alpha()


def text(superficie, fonte, valor, cor, posicao, ancora='topleft'):
    """Escreve valor na superfície, alinhado pelo ponto `ancora` do retângulo do texto."""
    imagem = fonte.render(str(valor), True, cor)
    superficie.blit(imagem, imagem.get_rect(**{ancora: posicao}))


def item_sprite(tipo):
    return load_sprite(f'items/{tipo}.png')


def player_sprite(cor):
    return load_sprite('players/red_warrior.png' if cor == CORES.vermelho else 'players/blue_warrior.png')


def heart(superficie, x, y, nivel, cor):
    faccao = 'red' if cor == CORES.vermelho else 'blue'
    superficie.blit(load_sprite(f'ui/heart_{faccao}_{nivel}.png'), (x, y))