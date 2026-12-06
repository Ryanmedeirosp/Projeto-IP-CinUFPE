"""Integra os sistemas do primeiro checkpoint."""
from settings import CORES, CONTROLES, PARTIDA
from arena import Arena
from player import Player
from collectible import ItemManager
from hud import HUD

SOM_COLETA = {'moeda': 'moeda'}


def decide_winner(jogadores, tempo_restante):
    # A partida ainda está acontecendo
    if tempo_restante > 0:
        return None

    moedas_jogador_1 = jogadores[0].contadores['moeda']
    moedas_jogador_2 = jogadores[1].contadores['moeda']

    if moedas_jogador_1 > moedas_jogador_2:
        return (1, 'tempo')

    elif moedas_jogador_2 > moedas_jogador_1:
        return (2, 'tempo')

    else:
        return (0, 'tempo')


class Game:
    def __init__(self, fontes, audio=None, arena=None):
        self.arena = arena if (arena is not None) else Arena()  # Evita reconstruir arena a cada restart
        self.jogadores = [
            Player(1, self.arena.posicoes_iniciais[0], CORES.vermelho, CONTROLES["WASD"], (1, 0)),
            Player(2, self.arena.posicoes_iniciais[1], CORES.azul, CONTROLES["SETAS"], (-1, 0)),
        ]
        self.itens = ItemManager(self.arena, self.jogadores)
        self.painel = HUD(fontes)
        self.audio = audio
        self.resultado = None  # (vencedor, motivo) ; 0 = empate
        self.tempo_restante = PARTIDA.duracao

    def update(self, delta_tempo, teclas, elapsed):
        if self.resultado is not None:
            return

        for jogador in self.jogadores: 
            jogador.update(delta_tempo, teclas, self.arena)
        
        for tipo in self.itens.update(delta_tempo):
            if (self.audio): self.audio.tocar(SOM_COLETA.get(tipo, "pickup"))

        self.tempo_restante = max(0, self.tempo_restante - elapsed)

        self.resultado = decide_winner(self.jogadores, self.tempo_restante)

    def draw(self, superficie):
        superficie.fill(CORES.fundo)
        self.arena.draw(superficie)
        self.itens.draw(superficie)

        for jogador in self.jogadores:
            jogador.draw(superficie)
            
        self.painel.draw(superficie, self.jogadores, self.tempo_restante)