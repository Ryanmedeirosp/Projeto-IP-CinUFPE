"""Uma classe Player representa os dois jogadores; sem sprites de imagem."""
import pygame
from settings import JOGADOR, COLETAVEIS, COMBATE


class Player:
    def __init__(self, numero, posicao, cor, controles, direcao):
        self.numero = numero
        self.cor = cor
        self.controles = controles 
        self.posicao = pygame.Vector2(posicao)
        self.retangulo = pygame.Rect(0, 0, JOGADOR.tamanho, JOGADOR.tamanho)
        self.retangulo.center = posicao
        self.direcao = pygame.Vector2(direcao)
        # Coletaveis
        self.contadores = {tipo: 0 for tipo in COLETAVEIS.tipos}
        #Combate
        self.vida = COMBATE.vida_max
        self.arma = None
        self.usos = 0
        self.recarga = 0.0

    def update(self, delta_tempo, teclas, arena):

        self.recarga = max(0, self.recarga - delta_tempo)

        controles = self.controles

        delta_x = teclas[controles.direita] - teclas[controles.esquerda]
        delta_y = teclas[controles.baixo] - teclas[controles.cima]
        deslocamento = pygame.Vector2(delta_x, delta_y)


        if (deslocamento.length_squared() == 0): return

        # Normalização do deslocamento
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
        if (tipo != 'moeda' and self.arma is not None):
            return False
        self.contadores[tipo] += 1
        if (tipo != 'moeda'):
            self.arma, self.usos = tipo, COMBATE.usos_arma
        return True

    def usar_arma(self):
        #Autoriza e gasta um ataque
        if (self.arma is None or self.recarga > 0):
            return None
        tipo = self.arma
        self.recarga = COMBATE.recarga
        self.usos -= 1
        if (self.usos == 0):
            self.arma = None
        return tipo

    def receber_dano(self):
        self.vida = max(0, self.vida - COMBATE.dano)

    def draw(self, superficie):
        pygame.draw.rect(superficie, self.cor, self.retangulo)