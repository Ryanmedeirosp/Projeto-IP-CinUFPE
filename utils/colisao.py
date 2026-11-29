# utils/colisao.py
# Dono: Ryan
# Colisões: círculo-retângulo, círculo-círculo, linha livre.
#
# Jogadores e flechas são círculos (centro + raio); obstáculos são pygame.Rect.
# Todas as funções são puras: recebem posições e devolvem resultados,
# sem alterar os objetos recebidos.
import pygame

from configuracao import FATOR_SEPARACAO_JOGADORES


def ponto_mais_proximo_retangulo(ponto, rect):
    """Ponto do retângulo (borda ou interior) mais próximo de `ponto`."""
    x = max(rect.left, min(ponto[0], rect.right))
    y = max(rect.top, min(ponto[1], rect.bottom))
    return pygame.Vector2(x, y)


def distancia_ponto_retangulo(ponto, rect):
    """Distância de um ponto até o retângulo (0 se estiver dentro)."""
    return pygame.Vector2(ponto).distance_to(ponto_mais_proximo_retangulo(ponto, rect))


def distancia_retangulos(r1, r2):
    """Menor distância entre as bordas de dois retângulos (0 se se tocam)."""
    dx = max(r2.left - r1.right, r1.left - r2.right, 0)
    dy = max(r2.top - r1.bottom, r1.top - r2.bottom, 0)
    return (dx * dx + dy * dy) ** 0.5


def circulo_retangulo(centro, raio, rect):
    """True se o círculo invade o retângulo (encostar não conta)."""
    mais_proximo = ponto_mais_proximo_retangulo(centro, rect)
    return pygame.Vector2(centro).distance_squared_to(mais_proximo) < raio * raio


def empurrar_para_fora(centro, raio, rect):
    """Devolve o novo centro do círculo, encostado no retângulo sem invadi-lo.

    Se o círculo não invade o retângulo, devolve o próprio centro.
    Se o centro está dentro do retângulo, empurra pelo lado mais próximo.
    """
    centro = pygame.Vector2(centro)
    if not circulo_retangulo(centro, raio, rect):
        return centro

    mais_proximo = ponto_mais_proximo_retangulo(centro, rect)
    diferenca = centro - mais_proximo
    if diferenca.length_squared() > 0:
        return mais_proximo + diferenca.normalize() * raio

    # Centro dentro do retângulo: sai pelo lado de menor penetração.
    saidas = [
        (centro.x - rect.left, pygame.Vector2(rect.left - raio, centro.y)),
        (rect.right - centro.x, pygame.Vector2(rect.right + raio, centro.y)),
        (centro.y - rect.top, pygame.Vector2(centro.x, rect.top - raio)),
        (rect.bottom - centro.y, pygame.Vector2(centro.x, rect.bottom + raio)),
    ]
    return min(saidas, key=lambda saida: saida[0])[1]


def circulo_circulo(centro1, raio1, centro2, raio2):
    """True se os dois círculos se sobrepõem (encostar não conta)."""
    soma = raio1 + raio2
    return pygame.Vector2(centro1).distance_squared_to(centro2) < soma * soma


def separar_circulos(centro1, raio1, centro2, raio2, fator=FATOR_SEPARACAO_JOGADORES):
    """Separação suave entre dois círculos sobrepostos.

    Devolve (deslocamento1, deslocamento2): somar cada um ao centro do
    respectivo círculo. A cada chamada desfaz `fator` da sobreposição,
    metade para cada lado, para ninguém ficar preso nem ser teleportado.
    Centros iguais usam a direção (1, 0), evitando normalizar vetor zero.
    """
    centro1 = pygame.Vector2(centro1)
    centro2 = pygame.Vector2(centro2)
    if not circulo_circulo(centro1, raio1, centro2, raio2):
        return pygame.Vector2(0, 0), pygame.Vector2(0, 0)

    diferenca = centro1 - centro2
    distancia = diferenca.length()
    direcao = diferenca / distancia if distancia > 0 else pygame.Vector2(1, 0)
    sobreposicao = raio1 + raio2 - distancia
    passo = direcao * (sobreposicao * fator / 2)
    return passo, -passo


def linha_livre(a, b, obstaculos):
    """True se o segmento de a até b não atravessa nenhum obstáculo (Rect.clipline)."""
    for rect in obstaculos:
        if rect.clipline(a, b):
            return False
    return True


def manter_na_arena(centro, raio, largura, altura):
    """Devolve o centro limitado para o círculo ficar inteiro dentro da arena."""
    x = max(raio, min(centro[0], largura - raio))
    y = max(raio, min(centro[1], altura - raio))
    return pygame.Vector2(x, y)
