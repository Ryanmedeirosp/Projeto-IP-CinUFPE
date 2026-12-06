"""Mapa fixo em tiles: # é parede; . é chão. A colisão segue a matriz.

A arte da arena é um PNG pronto (gerado por tools/generate_assets.py) e a
matriz de colisão fica em arena.txt. Os dois arquivos são alinhados tile a
tile, então o que o jogador vê é exatamente onde ele bate.
"""
import random
from pathlib import Path
import pygame
from settings import ARENA, COLETAVEIS

PASTA_MAPAS = Path(__file__).resolve().parent / 'assets' / 'maps'
CAMINHO_MAPA = PASTA_MAPAS / 'arena.txt'
CAMINHO_IMAGEM = PASTA_MAPAS / 'arena.png'
MATRIZ_MAPA = CAMINHO_MAPA.read_text(encoding='utf-8').splitlines()

LARGURA_PX = ARENA.colunas * ARENA.tamanho_celula
ALTURA_PX  = ARENA.linhas  * ARENA.tamanho_celula


def validar_matriz(matriz):
    # Garante o tamanho certo e so '#' e '.'
    tamanho_certo = len(matriz) == ARENA.linhas and all(len(linha) == ARENA.colunas for linha in matriz)
    simbolos_certos = all(set(linha) <= {"#", "."} for linha in matriz)
    if (not (tamanho_certo and simbolos_certos)): raise ValueError("Matriz da arena inválida")

class Arena:
    def __init__(self, caminho_imagem=CAMINHO_IMAGEM):
        validar_matriz(MATRIZ_MAPA)
        self.imagem = self.carregar_imagem(caminho_imagem)
        self.retangulo = pygame.Rect(ARENA.x, ARENA.y, LARGURA_PX, ALTURA_PX)
        self.paredes, self.chao = self.ler_tiles()
        self.posicoes_iniciais = [self.tile_center(*ARENA.inicio_jogador1), self.tile_center(*ARENA.inicio_jogador2)]
    
    
    @staticmethod
    def carregar_imagem(caminho):
        imagem = pygame.image.load(str(caminho)).convert()
        if (imagem.get_size() != (LARGURA_PX, ALTURA_PX)): raise ValueError('A imagem não corresponde as dimensões da matriz')
        return imagem
    
    
    @staticmethod
    def ler_tiles():
        lado = ARENA.tamanho_celula
        paredes, chao = [], []
        for y, linha in enumerate(MATRIZ_MAPA):
            for x, celula in enumerate(linha):
                retangulo = pygame.Rect(ARENA.x + x * lado, ARENA.y + y * lado, lado, lado)
                if (celula == "#"):    paredes.append(retangulo)
                else:                  chao.append(retangulo.center)
        return paredes, chao
        
    
    def tile_center(self, x, y):
        lado = ARENA.tamanho_celula
        return ARENA.x + x * lado + lado // 2, ARENA.y + y * lado + lado // 2

    def collides(self, retangulo):
        return not self.retangulo.contains(retangulo) or retangulo.collidelist(self.paredes) != -1

    def clear_line(self, inicio, fim):
        """True se o segmento de inicio até fim não atravessa nenhuma parede (usado pela mira do arco)."""
        a = (int(inicio[0]), int(inicio[1]))
        b = (int(fim[0]), int(fim[1]))
        return not any(parede.clipline(a, b) for parede in self.paredes)

    def free_position(self, jogadores, itens):
        
        minimo = COLETAVEIS.distancia_minima_spawn ** 2   # Comparar o quadrado das distancias
        
        ocupadas = [objeto.retangulo.center for objeto in (*jogadores, *itens)]
        opcoes = [
            posicao 
            for posicao in self.chao
                if all((posicao[0] - x) ** 2 + (posicao[1] - y) ** 2 >= minimo 
                    for x, y in ocupadas)
        ]
        return random.choice(opcoes) if opcoes else None

    def draw(self, superficie):
        superficie.blit(self.imagem, (ARENA.x, ARENA.y))