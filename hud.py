"""Contadores, cronômetro e legenda da partida."""
import pygame
from settings import ARENA, CORES, PAINEL
from graphics import text

"""Segundos -> MM:SS"""
def formatar_tempo(segundos):
    segundos = max(0, int(segundos))
    return f'{segundos // 60:02d}:{segundos % 60:02d}'


class HUD:
    def __init__(self, fontes):
        self.fontes = fontes

    def draw(self, superficie, jogadores, tempo_restante, morte_subita=False):
        for jogador, x in zip(jogadores, PAINEL.colunas_x): 
            self._desenhar_jogador(superficie, jogador, x)

        if(morte_subita):
            text(superficie, self.fontes['media'], 'MORTE SÚBITA!', CORES.vermelho, PAINEL.posicao_tempo)
        else:
            text(superficie, self.fontes['media'], f'TEMPO: {formatar_tempo(tempo_restante)}', CORES.texto, PAINEL.posicao_tempo)
        self._desenhar_rodape(superficie)

    def _desenhar_jogador(self, superficie, jogador, x):
        titulo = f'JOGADOR {jogador.numero}  |  {PAINEL.nomes_controles[jogador.numero - 1]}'
        text(superficie, self.fontes['media'], titulo, jogador.cor, (x, PAINEL.y_titulo))

        for i, (tipo, rotulo, cor) in enumerate(PAINEL.contadores):
            posicao = (x + i * PAINEL.espaco_contador, PAINEL.y_contadores)
            text(superficie, self.fontes['pequena'], f'{rotulo}: {jogador.contadores[tipo]}', cor, posicao)

        if jogador.arma:
            arma = f'{jogador.arma} ({jogador.usos})'
        else:
            arma = '-'
        text(superficie, self.fontes['pequena'], f'Vida: {jogador.vida} Arma: {arma}', CORES.texto, (x, PAINEL.y_vida))

    def _desenhar_rodape(self, superficie):
        # A linha vai de uma ponta a outra da arena
        fim_x = ARENA.x + ARENA.colunas * ARENA.tamanho_celula
        pygame.draw.line(superficie, PAINEL.cor_linha, (ARENA.x, PAINEL.y_linha), (fim_x, PAINEL.y_linha), 1)
        text(superficie, self.fontes['pequena'], 'ESC: Pausa', CORES.texto, (PAINEL.x_rodape, PAINEL.y_dica))
        text(superficie, self.fontes['pequena'], 'Moeda: círculo amarelo   Espada: retângulo cinza   Arco: círculo marrom', PAINEL.cor_legenda, (PAINEL.x_rodape, PAINEL.y_legenda))