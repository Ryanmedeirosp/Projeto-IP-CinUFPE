# classes/mapa.py
# Dono: Ryan
# Arena: obstáculos e posições.
#
# O mapa é só dado (GDD 5.2): o jogo nunca escreve coordenadas no meio da
# lógica, sempre pergunta ao Mapa. Mapa() sem argumentos cria o Mapa 1.
import pygame

from configuracao import (
    LARGURA, ALTURA,
    MAPA_1_OBSTACULOS, MAPA_1_PONTOS_SURGIMENTO, MAPA_1_INICIOS,
    FOLGA_MINIMA_OBSTACULOS, DISTANCIA_MIN_PONTO_OBSTACULO, RAIO_JOGADOR,
    COR_OBSTACULO, COR_OBSTACULO_BORDA, COR_PONTO_SURGIMENTO,
)
from utils import colisao


class Mapa:
    def __init__(self, obstaculos=None, pontos_surgimento=None, inicios=None,
                 largura=LARGURA, altura=ALTURA, nome="Mapa 1"):
        if obstaculos is None:
            obstaculos = MAPA_1_OBSTACULOS
        if pontos_surgimento is None:
            pontos_surgimento = MAPA_1_PONTOS_SURGIMENTO
        if inicios is None:
            inicios = MAPA_1_INICIOS

        self.nome = nome
        self.largura = largura
        self.altura = altura
        self.obstaculos = [pygame.Rect(o) for o in obstaculos]                 # lista de pygame.Rect
        self.pontos_surgimento = [pygame.Vector2(p) for p in pontos_surgimento]  # onde itens podem surgir
        self.inicios = [pygame.Vector2(p) for p in inicios]                    # posições iniciais dos dois jogadores

    def linha_livre(self, a, b):
        """True se o segmento de a até b não atravessa nenhum obstáculo."""
        return colisao.linha_livre(a, b, self.obstaculos)

    def colide(self, centro, raio):
        """True se o círculo invade algum obstáculo ou sai da arena (ex.: flecha)."""
        if (centro[0] - raio < 0 or centro[0] + raio > self.largura
                or centro[1] - raio < 0 or centro[1] + raio > self.altura):
            return True
        return any(colisao.circulo_retangulo(centro, raio, r) for r in self.obstaculos)

    def resolver_colisao(self, centro, raio):
        """Devolve o centro corrigido: fora dos obstáculos e dentro da arena."""
        centro = pygame.Vector2(centro)
        for rect in self.obstaculos:
            centro = colisao.empurrar_para_fora(centro, raio, rect)
        return colisao.manter_na_arena(centro, raio, self.largura, self.altura)

    def draw(self, tela, depuracao=False):
        """Desenha os obstáculos. Com depuracao=True (F1), mostra também os pontos de surgimento."""
        for rect in self.obstaculos:
            pygame.draw.rect(tela, COR_OBSTACULO, rect)
            pygame.draw.rect(tela, COR_OBSTACULO_BORDA, rect, 2)

        if depuracao:
            for ponto in self.pontos_surgimento:
                pygame.draw.circle(tela, COR_PONTO_SURGIMENTO, (round(ponto.x), round(ponto.y)), 3)


def criar_mapa_1():
    """Mapa 1 do GDD (seção 5.1)."""
    return Mapa()


def _tem_espelho(pontos, alvo, tolerancia=0.5):
    return any(p.distance_to(alvo) <= tolerancia for p in pontos)


def validar_mapa(mapa):
    """Confere as regras da seção 5.3 do GDD.

    Devolve uma lista de mensagens de erro; lista vazia significa mapa válido.
    """
    erros = []
    largura, altura = mapa.largura, mapa.altura
    arena = pygame.Rect(0, 0, largura, altura)

    # Obstáculos: dentro da arena e com folga das paredes.
    for rect in mapa.obstaculos:
        if not arena.contains(rect):
            erros.append(f"obstáculo {tuple(rect)} sai da arena")
            continue
        folga_parede = min(rect.left, rect.top, largura - rect.right, altura - rect.bottom)
        if folga_parede < FOLGA_MINIMA_OBSTACULOS:
            erros.append(f"obstáculo {tuple(rect)} a {folga_parede} px da parede "
                         f"(mínimo {FOLGA_MINIMA_OBSTACULOS})")

    # Folga entre obstáculos.
    for i, r1 in enumerate(mapa.obstaculos):
        for r2 in mapa.obstaculos[i + 1:]:
            folga = colisao.distancia_retangulos(r1, r2)
            if folga < FOLGA_MINIMA_OBSTACULOS:
                erros.append(f"obstáculos {tuple(r1)} e {tuple(r2)} a {folga:.0f} px "
                             f"(mínimo {FOLGA_MINIMA_OBSTACULOS})")

    # Simetria dos obstáculos nos dois eixos.
    retangulos = {tuple(r) for r in mapa.obstaculos}
    for r in mapa.obstaculos:
        espelho_x = (largura - r.right, r.top, r.width, r.height)
        espelho_y = (r.left, altura - r.bottom, r.width, r.height)
        if espelho_x not in retangulos:
            erros.append(f"obstáculo {tuple(r)} sem espelho horizontal {espelho_x}")
        if espelho_y not in retangulos:
            erros.append(f"obstáculo {tuple(r)} sem espelho vertical {espelho_y}")

    # Pontos de surgimento: dentro da arena, longe dos obstáculos e simétricos.
    for p in mapa.pontos_surgimento:
        if not (0 <= p.x <= largura and 0 <= p.y <= altura):
            erros.append(f"ponto {tuple(p)} fora da arena")
        for rect in mapa.obstaculos:
            distancia = colisao.distancia_ponto_retangulo(p, rect)
            if distancia < DISTANCIA_MIN_PONTO_OBSTACULO:
                erros.append(f"ponto {tuple(p)} a {distancia:.0f} px do obstáculo {tuple(rect)} "
                             f"(mínimo {DISTANCIA_MIN_PONTO_OBSTACULO})")
        if not _tem_espelho(mapa.pontos_surgimento, pygame.Vector2(largura - p.x, p.y)):
            erros.append(f"ponto {tuple(p)} sem espelho horizontal")
        if not _tem_espelho(mapa.pontos_surgimento, pygame.Vector2(p.x, altura - p.y)):
            erros.append(f"ponto {tuple(p)} sem espelho vertical")

    # Posições iniciais: duas, espelhadas, sem invadir obstáculos.
    if len(mapa.inicios) != 2:
        erros.append(f"o mapa precisa de 2 posições iniciais, tem {len(mapa.inicios)}")
    else:
        a, b = mapa.inicios
        if a.distance_to(pygame.Vector2(largura - b.x, b.y)) > 0.5:
            erros.append("posições iniciais não são espelhadas na horizontal")
    for inicio in mapa.inicios:
        if mapa.colide(inicio, RAIO_JOGADOR):
            erros.append(f"posição inicial {tuple(inicio)} invade obstáculo ou parede")

    return erros
