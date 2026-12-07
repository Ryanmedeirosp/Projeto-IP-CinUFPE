"""HUD: corações, cronômetro, coletáveis, arma equipada e recarga."""
import math
import pygame
from settings import ARENA, CORES, PAINEL, COMBATE, TELA
from graphics import text, item_sprite, heart


def formatar_tempo(segundos):
    segundos = max(0, math.ceil(segundos))
    return f'{segundos // 60:02d}:{segundos % 60:02d}'


class HUD:
    def __init__(self, fontes):
        self.fontes = fontes
        self.icones = {}

    def _carregar_icones(self):
        # O graphics.py mantém o cache dos PNGs. A HUD só guarda referências.
        self.icones = {tipo: item_sprite(tipo) for tipo, _, _ in PAINEL.contadores}

    def draw(self, superficie, jogadores, tempo_restante, morte_subita=False):
        if not self.icones:
            self._carregar_icones()
        pygame.draw.rect(superficie, CORES.painel,
                         (16, 12, TELA.largura - 32, ARENA.y - 22), border_radius=9)
        for jogador, x in zip(jogadores, (30, TELA.largura - 284)):
            self._desenhar_jogador(superficie, jogador, x)
        self._desenhar_tempo(superficie, tempo_restante, morte_subita)
        self._desenhar_rodape(superficie, jogadores)

    def _desenhar_tempo(self, superficie, tempo_restante, morte_subita):
        centro = TELA.centro_x
        if morte_subita:
            text(superficie, self.fontes['media'], 'MORTE SÚBITA!',
                 CORES.vermelho, (centro, 39), 'midtop')
        else:
            text(superficie, self.fontes['pequena'], 'TEMPO RESTANTE',
                 CORES.texto_apagado, (centro, 20), 'midtop')
            cor = CORES.vermelho if tempo_restante <= 10 else CORES.texto
            text(superficie, self.fontes['media'], formatar_tempo(tempo_restante),
                 cor, (centro, 46), 'midtop')

    def _desenhar_jogador(self, superficie, jogador, x):
        nome = 'ESPARTA' if jogador.numero == 1 else 'ATENAS'
        controle = PAINEL.nomes_controles[jogador.numero - 1]
        text(superficie, self.fontes['media'], f'{nome} | {controle}',
             jogador.cor, (x, 18))
        for i in range(3):
            nivel = max(0, min(2, jogador.vida - 2 * i))
            heart(superficie, x + i * 34, 47, nivel, jogador.numero)
        superficie.blit(self.icones['moeda'], (x + 117, 48))
        text(superficie, self.fontes['media'], jogador.contadores['moeda'],
             CORES.dourado, (x + 145, 48))

    def _desenhar_recarga(self, superficie, jogador, x, y):
        progresso = 1 - jogador.recarga / COMBATE.recarga if COMBATE.recarga > 0 else 1
        progresso = max(0, min(1, progresso))
        largura = 126
        pygame.draw.rect(superficie, (68, 65, 62), (x, y, largura, 6), border_radius=3)
        preenchimento = round(largura * progresso)
        if jogador.arma is not None and preenchimento > 0:
            pygame.draw.rect(superficie, jogador.cor,
                             (x, y, preenchimento, 6), border_radius=3)

    def _desenhar_rodape(self, superficie, jogadores):
        y = ARENA.y + ARENA.linhas * ARENA.tamanho_celula + 9
        pygame.draw.rect(superficie, CORES.painel,
                         (16, y, TELA.largura - 32, 55), border_radius=8)
        for jogador, x in zip(jogadores, (30, TELA.largura - 435)):
            for i, (tipo, _, cor) in enumerate(PAINEL.contadores):
                posicao_x = x + i * 64
                superficie.blit(self.icones[tipo], (posicao_x, y + 12))
                text(superficie, self.fontes['pequena'], jogador.contadores[tipo],
                     cor, (posicao_x + 25, y + 16))
            if jogador.arma:
                nome = {'espada': 'Espada', 'arco': 'Arco'}[jogador.arma]
                arma = f'{nome} {jogador.usos}/{COMBATE.usos_arma}'
            else:
                arma = 'Sem arma'
            text(superficie, self.fontes['pequena'], arma, jogador.cor, (x + 195, y + 6))
            self._desenhar_recarga(superficie, jogador, x + 195, y + 32)
        text(superficie, self.fontes['pequena'], 'ESC: Pausa', CORES.texto_apagado,
             (TELA.centro_x, y + 20), 'midtop')
