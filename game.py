"""Integra os sistemas do primeiro checkpoint."""
from settings import CORES, CONTROLES, PARTIDA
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
        self.tempo_restante = PARTIDA.duracao

    def encerrar_por_tempo(self):
        moedas_jogador_1 = self.jogadores[0].contadores['moeda']
        moedas_jogador_2 = self.jogadores[1].contadores['moeda']

        if moedas_jogador_1 > moedas_jogador_2:
            vencedor = 1
        elif moedas_jogador_2 > moedas_jogador_1:
            vencedor = 2
        else:
            vencedor = 0

        self.resultado = (vencedor, 'tempo')

    def update(self, delta_tempo, teclas):
        if self.resultado is not None:
            return

        for jogador in self.jogadores: 
            jogador.update(delta_tempo, teclas, self.arena)
        
        for tipo in self.itens.update(delta_tempo):
            # self.audio.tocar(tipo)
            pass

        self.tempo_restante = max(0, self.tempo_restante - delta_tempo)

        if self.tempo_restante == 0:
            self.encerrar_por_tempo()

    def draw(self, superficie):
        superficie.fill(CORES.fundo)
        self.arena.draw(superficie)
        self.itens.draw(superficie)

        for jogador in self.jogadores:
            jogador.draw(superficie)
            
        self.painel.draw(superficie, self.jogadores, self.tempo_restante)