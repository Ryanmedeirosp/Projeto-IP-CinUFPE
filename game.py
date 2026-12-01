"""Integra os sistemas do primeiro checkpoint."""
from settings import *
from arena import Arena
from player import Player
from collectible import ItemManager
from hud import HUD


class Game:
    def __init__(self, fontes):
        self.arena = Arena()
        self.jogadores = [
            Player(1, self.arena.posicoes_iniciais[0], VERMELHO, CONTROLES[0], (1, 0)),
            Player(2, self.arena.posicoes_iniciais[1], AZUL, CONTROLES[1], (-1, 0)),
        ]
        self.itens = ItemManager(self.arena, self.jogadores)
        self.painel = HUD(fontes)

    def update(self, delta_tempo, teclas):
        for jogador in self.jogadores:
            jogador.update(delta_tempo, teclas, self.arena)
        self.itens.update(delta_tempo)

    def draw(self, superficie):
        superficie.fill(COR_FUNDO)
        self.arena.draw(superficie)
        self.itens.draw(superficie)
        for jogador in self.jogadores:
            jogador.draw(superficie)
        self.painel.draw(superficie, self.jogadores)
