"""Personagens: movimento, colisão, vida, inventário e sprites."""
import pygame
from settings import JOGADOR, COLETAVEIS, COMBATE
from graphics import player_sprite, item_sprite


class Player(pygame.sprite.Sprite):
    def __init__(self, numero, posicao, cor, controles, direcao):
        super().__init__()
        self.numero = numero
        self.cor = cor
        self.controles = controles
        self.posicao = pygame.Vector2(posicao)
        self.retangulo = pygame.Rect(0, 0, JOGADOR.tamanho, JOGADOR.tamanho)
        self.retangulo.center = posicao
        self.rect = self.retangulo  # Alias para a interface Sprite; mesma hitbox.
        self.direcao = pygame.Vector2(direcao)
        self.contadores = {tipo: 0 for tipo in COLETAVEIS.tipos}
        self.vida = COMBATE.vida_max
        self.arma = None
        self.usos = 0
        self.recarga = 0.0
        self.tempo_efeito_dano = 0.0

        # O graphics.py precisa de uma janela para convert_alpha().
        # Carregamos no primeiro draw se o objeto nasceu antes da janela.
        self.image = pygame.Surface(self.retangulo.size, pygame.SRCALPHA)
        self.imagem_original = None
        self.icones_armas = {}
        if pygame.display.get_surface() is not None:
            self._carregar_imagens()

    def _carregar_imagens(self):
        self.imagem_original = player_sprite(self.numero)
        self.image = self.imagem_original
        # As imagens fornecidas têm orientações diferentes: espada NE, arco E.
        # Corrigimos ambas para cima uma vez, antes da rotação pelo movimento.
        self.icones_armas = {
            'espada': pygame.transform.rotate(
                pygame.transform.scale(item_sprite('espada'), (22, 22)), 45),
            'arco': pygame.transform.rotate(
                pygame.transform.scale(item_sprite('arco'), (22, 22)), 90),
        }

    def update(self, delta_tempo, teclas, arena):
        self.recarga = max(0, self.recarga - delta_tempo)
        self.tempo_efeito_dano = max(0, self.tempo_efeito_dano - delta_tempo)
        controles = self.controles
        delta_x = int(teclas[controles.direita]) - int(teclas[controles.esquerda])
        delta_y = int(teclas[controles.baixo]) - int(teclas[controles.cima])
        deslocamento = pygame.Vector2(delta_x, delta_y)
        if deslocamento.length_squared() == 0:
            return
        deslocamento = deslocamento.normalize()
        self.direcao = deslocamento
        # Testar X e Y separadamente permite deslizar junto às paredes.
        for eixo in (0, 1):
            anterior = self.posicao[eixo]
            self.posicao[eixo] += deslocamento[eixo] * JOGADOR.velocidade * delta_tempo
            self.sincronizar_retangulo()
            if arena.collides(self.retangulo):
                self.posicao[eixo] = anterior
                self.sincronizar_retangulo()

    def sincronizar_retangulo(self):
        self.retangulo.center = (round(self.posicao.x), round(self.posicao.y))

    def collect(self, tipo):
        if tipo != 'moeda' and self.arma is not None:
            return False
        self.contadores[tipo] += 1
        if tipo != 'moeda':
            self.arma, self.usos = tipo, COMBATE.usos_arma
        return True

    def usar_arma(self):
        if self.arma is None or self.recarga > 0:
            return None
        tipo = self.arma
        self.recarga = COMBATE.recarga
        self.usos -= 1
        if self.usos == 0:
            self.arma = None
        return tipo

    def receber_dano(self):
        self.vida = max(0, self.vida - COMBATE.dano)
        self.tempo_efeito_dano = 0.18

    def _desenhar_arma(self, superficie, angulo):
        if self.arma is None:
            return
        perpendicular = pygame.Vector2(-self.direcao.y, self.direcao.x)
        posicao_arma = self.posicao + perpendicular * 15
        imagem_arma = pygame.transform.rotate(self.icones_armas[self.arma], -angulo)
        centro = (round(posicao_arma.x), round(posicao_arma.y))
        superficie.blit(imagem_arma, imagem_arma.get_rect(center=centro))

    def draw(self, superficie):
        if self.imagem_original is None:
            self._carregar_imagens()
        angulo = pygame.Vector2(0, -1).angle_to(self.direcao)
        imagem = pygame.transform.rotate(self.imagem_original, -angulo)
        superficie.blit(imagem, imagem.get_rect(center=self.retangulo.center))
        self._desenhar_arma(superficie, angulo)
        if self.tempo_efeito_dano > 0:
            pygame.draw.circle(superficie, (255, 240, 230),
                               self.retangulo.center, 18, 2)
