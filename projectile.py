"""Flechas retas, com colisão contra paredes e inimigo."""
import pygame
from settings import COMBATE, CORES


class Projectile:
    def __init__(self, dono):
        self.dono = dono                          # quem atirou (para saber quem é o alvo)
        self.direcao = dono.direcao.copy()        # copy: a flecha não acompanha o jogador depois
        self.posicao = dono.posicao.copy()
        self.tempo_vida = COMBATE.duracao_flecha
        self.viva = True

    def update(self, delta_tempo, arena, alvo):
        """Move a flecha. Devolve True se acertou o alvo neste frame."""
        self.tempo_vida -= delta_tempo
        if (self.tempo_vida <= 0):
            self.viva = False
            return False

        # Passos curtos evitam atravessar paredes e jogadores em frames lentos
        distancia = COMBATE.velocidade_flecha * delta_tempo
        passos = max(1, int(distancia / 4) + 1)

        for _ in range(passos):
            self.posicao += self.direcao * (distancia / passos)
            hitbox = pygame.Rect(0, 0, 8, 8)
            hitbox.center = (round(self.posicao.x), round(self.posicao.y))

            # A parede é testada antes do jogador: ela bloqueia o golpe
            if (arena.collides(hitbox)):
                self.viva = False
                return False

            if (hitbox.colliderect(alvo.retangulo)):
                self.viva = False
                return True

        return False

    def draw(self, superficie):
        ponta = (round(self.posicao.x), round(self.posicao.y))
        cauda = self.posicao - self.direcao * 14
        cauda = (round(cauda.x), round(cauda.y))
        pygame.draw.line(superficie, CORES.marrom, cauda, ponta, 3)
        pygame.draw.circle(superficie, CORES.prateado, ponta, 3)
