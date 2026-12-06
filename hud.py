"""Contadores separados por jogador, sem imagens."""
import pygame
from settings import CORES


class HUD:
    def __init__(self, fontes):
        self.fontes = fontes

    def text(self, superficie, valor, posicao, cor=CORES.texto, tamanho='pequena'):
        superficie.blit(self.fontes[tamanho].render(valor, True, cor), posicao)

    def draw(self, superficie, jogadores, tempo_restante):
        for jogador, x in zip(jogadores, (30, 560)):
            controles = 'WASD' if jogador.numero == 1 else 'SETAS'
            self.text(superficie, f'JOGADOR {jogador.numero}  |  {controles}', (x, 14), jogador.cor, 'media')
            self.text(superficie, f'Moedas: {jogador.contadores["moeda"]}', (x, 52), CORES.dourado)
            self.text(superficie, f'Espadas: {jogador.contadores["espada"]}', (x + 135, 52), CORES.prateado)
            self.text(superficie, f'Arcos: {jogador.contadores["arco"]}', (x + 280, 52), CORES.marrom)
            if jogador.arma:
                arma = f'{jogador.arma} ({jogador.usos})'
            else:
                arma = '-'
            self.text(superficie, f'Vida: {jogador.vida} Arma: {arma}', (x, 68), CORES.texto)

        tempo = max(0, int(tempo_restante))
        texto_tempo = f'TEMPO: {tempo // 60:02d}:{tempo % 60:02d}'
        self.text(superficie, texto_tempo, (340, 15), CORES.texto, 'media')
        
        pygame.draw.line(superficie, (65, 68, 75), (30, 88), (930, 88), 1)
        self.text(superficie, 'ESC: Pause', (30, 665))
        self.text(superficie, 'Moeda: círculo amarelo   Espada: retângulo cinza   Arco: círculo marrom', (30, 691), (170, 175, 185))