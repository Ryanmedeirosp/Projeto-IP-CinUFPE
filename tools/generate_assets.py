"""Gera os PNGs do jogo a partir de código, sem desenhar nada em tempo real.

Parte do mapa: lê assets/maps/arena.txt e produz assets/maps/arena.png com o
mesmo tamanho da matriz (COLUNAS x LINHAS tiles de TAMANHO_CELULA px).
A arte é feita em baixa resolução (meio tile) e ampliada 2x sem suavização,
para manter o visual de pixel art.

Rodar a partir da raiz do projeto:
    python tools/generate_assets.py
"""
import os
import random
import sys
from pathlib import Path

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ))

import pygame
from settings import ARENA
COLUNAS, LINHAS, TAMANHO_CELULA = ARENA.colunas, ARENA.linhas, ARENA.tamanho_celula

MAPAS = RAIZ / 'assets' / 'maps'
PIXEL = TAMANHO_CELULA // 2  # cada tile é desenhado com 18x18 e ampliado 2x

AREIA = [(196, 168, 118), (204, 176, 126), (188, 160, 110)]
REJUNTE = (160, 134, 92)
SOMBRA = (150, 124, 84)
MARMORE = (226, 222, 210)
MARMORE_LUZ = (246, 243, 233)
MARMORE_ESCURO = (170, 165, 152)
BORDA = (92, 86, 76)


def ler_matriz():
    linhas = (MAPAS / 'arena.txt').read_text(encoding='utf-8').splitlines()
    if len(linhas) != LINHAS or any(len(l) != COLUNAS or set(l) - {'#', '.'} for l in linhas):
        raise ValueError('Matriz da arena inválida')
    return linhas


def desenhar_chao(arte, x, y, rng):
    rect = pygame.Rect(x * PIXEL, y * PIXEL, PIXEL, PIXEL)
    arte.fill(rng.choice(AREIA), rect)
    # rejunte das lajes: uma linha em cima e outra à esquerda de cada tile
    pygame.draw.line(arte, REJUNTE, rect.topleft, (rect.right - 1, rect.top))
    pygame.draw.line(arte, REJUNTE, rect.topleft, (rect.left, rect.bottom - 1))
    for _ in range(3):  # grãos de areia
        arte.set_at((rect.x + rng.randrange(2, PIXEL), rect.y + rng.randrange(2, PIXEL)), REJUNTE)


def desenhar_parede(arte, x, y, matriz):
    rect = pygame.Rect(x * PIXEL, y * PIXEL, PIXEL, PIXEL)
    arte.fill(MARMORE, rect)
    pygame.draw.line(arte, MARMORE_LUZ, rect.topleft, (rect.right - 1, rect.top), 2)
    pygame.draw.line(arte, MARMORE_ESCURO, (rect.left, rect.bottom - 3), (rect.right - 1, rect.bottom - 3), 3)
    # blocos de pedra alternados, como uma parede de templo
    meio = rect.y + PIXEL // 2
    pygame.draw.line(arte, MARMORE_ESCURO, (rect.left, meio), (rect.right - 1, meio))
    deslocamento = PIXEL // 2 if y % 2 else 0
    pygame.draw.line(arte, MARMORE_ESCURO, (rect.x + deslocamento, rect.y + 2), (rect.x + deslocamento, meio))
    # contorno só nos lados que encostam no chão
    vizinhos = {'cima': (0, -1), 'baixo': (0, 1), 'esquerda': (-1, 0), 'direita': (1, 0)}
    for lado, (dx, dy) in vizinhos.items():
        vx, vy = x + dx, y + dy
        if 0 <= vx < COLUNAS and 0 <= vy < LINHAS and matriz[vy][vx] == '.':
            if lado == 'cima':
                pygame.draw.line(arte, BORDA, rect.topleft, (rect.right - 1, rect.top))
            elif lado == 'baixo':
                pygame.draw.line(arte, BORDA, (rect.left, rect.bottom - 1), (rect.right - 1, rect.bottom - 1))
            elif lado == 'esquerda':
                pygame.draw.line(arte, BORDA, rect.topleft, (rect.left, rect.bottom - 1))
            else:
                pygame.draw.line(arte, BORDA, (rect.right - 1, rect.top), (rect.right - 1, rect.bottom - 1))


def gerar_mapa():
    matriz = ler_matriz()
    rng = random.Random(31)  # semente fixa: a mesma arte em toda máquina
    arte = pygame.Surface((COLUNAS * PIXEL, LINHAS * PIXEL))
    for y, linha in enumerate(matriz):
        for x, celula in enumerate(linha):
            if celula == '.':
                desenhar_chao(arte, x, y, rng)
                if y > 0 and matriz[y - 1][x] == '#':  # sombra projetada pela parede de cima
                    arte.fill(SOMBRA, (x * PIXEL, y * PIXEL, PIXEL, 3))
    for y, linha in enumerate(matriz):
        for x, celula in enumerate(linha):
            if celula == '#':
                desenhar_parede(arte, x, y, matriz)
    imagem = pygame.transform.scale(arte, (COLUNAS * TAMANHO_CELULA, LINHAS * TAMANHO_CELULA))
    pygame.image.save(imagem, str(MAPAS / 'arena.png'))
    return imagem


if __name__ == '__main__':
    pygame.init()
    imagem = gerar_mapa()
    print('arena.png gerado:', imagem.get_size())
