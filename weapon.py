"""Regras de ataque e efeitos visuais."""
import pygame
from settings import COMBATE, CORES
from projectile import Projectile


class Combat:
    def __init__(self):
        self.projeteis = []   # flechas em jogo
        self.golpes = []      # efeitos visuais da espada: [posicao, direcao, tempo, cor]

    def atacar(self, jogador, alvo, arena):
        """Devolve (tipo, acertou). Quem tira a vida é o Game, não o Combat."""
        tipo = jogador.usar_arma()      # None se não puder atacar

        if (tipo == 'espada'):
            self.golpes.append([jogador.posicao.copy(), jogador.direcao.copy(), COMBATE.duracao_golpe, jogador.cor])

            # Vetor do atacante até o alvo
            deslocamento = alvo.posicao - jogador.posicao

            # Cone frontal de 100 graus: produto escalar >= cos(50 graus)
            no_cone = (deslocamento.length_squared() == 0
                       or jogador.direcao.dot(deslocamento.normalize()) >= COMBATE.cos_cone)

            acertou = (deslocamento.length() <= COMBATE.alcance_espada
                       and no_cone
                       and arena.clear_line(jogador.posicao, alvo.posicao))
            return tipo, acertou

        if (tipo == 'arco'):
            self.projeteis.append(Projectile(jogador))

        return tipo, False              # flecha ainda não acertou ninguém

    def update(self, delta_tempo, arena, jogadores):
        """Atualiza flechas e efeitos. Devolve a lista de alvos atingidos por flechas."""
        acertos = []

        for flecha in self.projeteis[:]:
            alvo = jogadores[1] if (flecha.dono is jogadores[0]) else jogadores[0]
            if (flecha.update(delta_tempo, arena, alvo)):
                acertos.append(alvo)
            if (not flecha.viva):
                self.projeteis.remove(flecha)

        for golpe in self.golpes[:]:
            golpe[2] -= delta_tempo
            if (golpe[2] <= 0):
                self.golpes.remove(golpe)

        return acertos

    def draw(self, superficie):
        for flecha in self.projeteis:
            flecha.draw(superficie)

        # O desenho é só visual: não é a hitbox real da espada
        for posicao, direcao, _, cor in self.golpes:
            pontos = []
            for raio, angulos in ((COMBATE.alcance_espada, range(-50, 51, 10)),
                                  (COMBATE.alcance_espada - 9, range(50, -51, -10))):
                for angulo in angulos:
                    pontos.append(posicao + direcao.rotate(angulo) * raio)
            pygame.draw.polygon(superficie, CORES.prateado, pontos)
            pygame.draw.lines(superficie, cor, True, pontos, 2)
