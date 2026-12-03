"""Uma classe Player representa os dois jogadores; sem sprites de imagem."""
import pygame
from settings import JOGADOR, COLETAVEIS


class Player:
    def __init__(self, numero, posicao, cor, controles, direcao):
        self.numero = numero
        self.cor = cor
        self.controles = controles  # um objeto Controles (cima, baixo, esquerda, direita)
        self.posicao = pygame.Vector2(posicao)
        self.retangulo = pygame.Rect(0, 0, JOGADOR.tamanho, JOGADOR.tamanho)
        self.retangulo.center = posicao
        self.direcao = pygame.Vector2(direcao)
        # Contador de coletáveis
        self.contadores = {tipo: 0 for tipo in COLETAVEIS.tipos}

    def update(self, delta_tempo, teclas, arena):
        controles = self.controles

        delta_x = teclas[controles.direita] - teclas[controles.esquerda]
        delta_y = teclas[controles.baixo] - teclas[controles.cima]
        deslocamento = pygame.Vector2(delta_x, delta_y)

        # Parado: não anda e mantém a última direção (o ataque vai precisar dela)
        if (deslocamento.length_squared() == 0): return

        # Normalização: a diagonal não pode ser mais rápida que a reta
        deslocamento = deslocamento.normalize()
        self.direcao = deslocamento

        # Testar X e Y separadamente permite deslizar pelas paredes
        for eixo in (0, 1):  # 0 = x ; 1 = y
            anterior = self.posicao[eixo]
            self.posicao[eixo] += deslocamento[eixo] * JOGADOR.velocidade * delta_tempo
            self.sincronizar_retangulo()

            if (arena.collides(self.retangulo)):
                self.posicao[eixo] = anterior
                self.sincronizar_retangulo()

    def sincronizar_retangulo(self): 
        self.retangulo.center = (round(self.posicao.x), round(self.posicao.y))

    def collect(self, tipo):
        # Neste checkpoint, armas são apenas itens de teste, sem inventário.
        self.contadores[tipo] += 1
        return True

    def draw(self, superficie):
        pygame.draw.rect(superficie, self.cor, self.retangulo)