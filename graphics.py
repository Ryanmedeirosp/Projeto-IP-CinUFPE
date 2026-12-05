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
LIMITE_CACHE_TEXTO = 256
_cache_texto = {}  # (id da fonte, texto, cor) -> imagem já desenhada

@lru_cache(maxsize=None)
def load_sprite(relativo):
    """Carrega assets/<relativo> com transparência e guarda no cache."""
    return pygame.image.load(str(PASTA_ASSETS / relativo)).convert_alpha()


# So chama fonte.render quando o texto aparece pela primeira vez
def renderizar(fonte, valor, cor):
    chave = (id(fonte), str(valor), cor)
    imagem = _cache_texto.get(chave)
    if (imagem is None):
        # Esvaziar cache caso cheio
        if (len(_cache_texto) >= LIMITE_CACHE_TEXTO):
            _cache_texto.clear()
        # Renderizar e colocar no cache
        imagem = fonte.render(str(valor), True, cor).convert_alpha()
        _cache_texto[chave] = imagem
    return imagem


def text(superficie, fonte, valor, cor, posicao, ancora='topleft'):
    """Escreve valor na superfície, alinhado pelo ponto `ancora` do retângulo do texto."""
    imagem = renderizar(fonte, valor, cor)
    superficie.blit(imagem, imagem.get_rect(**{ancora: posicao}))


def faccao(numero):
    """Nome da facção nos arquivos de arte: jogador 1 = red, jogador 2 = blue."""
    return 'red' if (numero == 1) else 'blue'


def item_sprite(tipo):
    return load_sprite(f'items/{tipo}.png')


def player_sprite(numero):
    return load_sprite(f'players/{faccao(numero)}_warrior.png')


def heart(superficie, x, y, nivel, numero):
    superficie.blit(load_sprite(f'ui/heart_{faccao(numero)}_{nivel}.png'), (x, y))