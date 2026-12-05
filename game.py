"""Integra os sistemas do primeiro checkpoint."""
from settings import CORES, CONTROLES
from arena import Arena
from player import Player
from collectible import ItemManager
from hud import HUD


class Game:
    def __init__(self, fontes, audio=None, arena=None):
        self.arena = arena if (arena is not None) else Arena()  # Evita reconstruir arena a cada restart
        self.jogadores = [
            Player(1, self.arena.posicoes_iniciais[0], CORES.vermelho, CONTROLES["WASD"], (1, 0)),
            Player(2, self.arena.posicoes_iniciais[1], CORES.azul, CONTROLES["SETAS"], (-1, 0)),
        ]
        self.itens = ItemManager(self.arena, self.jogadores)
        self.painel = HUD(fontes)
        # self.audio = audio
        self.resultado = None  # (vencedor, motivo) ; 0 = empate

    def update(self, delta_tempo, teclas):
        for jogador in self.jogadores: jogador.update(delta_tempo, teclas, self.arena)
        
        for tipo in self.itens.update(delta_tempo):
            # self.audio.tocar(tipo)
            pass

    def draw(self, superficie):
        superficie.fill(CORES.fundo)
        self.arena.draw(superficie)
        self.itens.draw(superficie)
        for jogador in self.jogadores:
            jogador.draw(superficie)
        self.painel.draw(superficie, self.jogadores)