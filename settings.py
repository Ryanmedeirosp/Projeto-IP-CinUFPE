"""Configurações do checkpoint 1."""
import pygame

LARGURA, ALTURA = 960, 720
FPS = 60
TAMANHO_CELULA = 36
COLUNAS, LINHAS = 25, 15
ARENA_X, ARENA_Y = 30, 104
VELOCIDADE_JOGADOR = 190
TAMANHO_JOGADOR = 24
INTERVALO_MOEDAS = 2.0
INTERVALO_ARMAS = 5.0
MAX_MOEDAS = 12
MAX_ARMAS = 4
MOEDAS_INICIAIS = 6
VERMELHO = (220, 62, 65)
AZUL = (62, 130, 231)
DOURADO = (242, 192, 73)
PRATEADO = (198, 204, 212)
MARROM = (190, 125, 65)
COR_FUNDO = (21, 23, 27)
COR_CHAO = (40, 43, 49)
COR_PAREDE = (120, 126, 137)
COR_TEXTO = (233, 235, 239)
CONTROLES = [
    {'cima': pygame.K_w, 'baixo': pygame.K_s, 'esquerda': pygame.K_a, 'direita': pygame.K_d},
    {'cima': pygame.K_UP, 'baixo': pygame.K_DOWN, 'esquerda': pygame.K_LEFT, 'direita': pygame.K_RIGHT},
]
