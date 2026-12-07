"""Integra os sistemas do primeiro checkpoint."""
from settings import CORES, CONTROLES, PARTIDA
from arena import Arena
from player import Player
from collectible import ItemManager
from hud import HUD
from weapon import Combat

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
    def __init__(self, fontes, audio=None, arena=None, morte_subita=False):
        self.arena = arena if (arena is not None) else Arena()  # Evita reconstruir arena a cada restart
        self.jogadores = [
            Player(1, self.arena.posicoes_iniciais[0], CORES.vermelho, CONTROLES["WASD"], (1, 0)),
            Player(2, self.arena.posicoes_iniciais[1], CORES.azul, CONTROLES["SETAS"], (-1, 0)),
        ]
        self.itens = ItemManager(self.arena, self.jogadores)
        self.combate = Combat()
        self.painel = HUD(fontes)
        self.audio = audio
        self.resultado = None  # (vencedor, motivo) ; 0 = empate
        self.tempo_restante = PARTIDA.duracao
        self.morte_subita = morte_subita
        if(morte_subita):
            for jogador in self.jogadores:
                jogador.vida = 1

    def encerrar_por_eliminacao(self):
        vida_1 = self.jogadores[0].vida
        vida_2 = self.jogadores[1].vida

        if vida_1 > 0 and vida_2 > 0:
            return

        if vida_1 != vida_2:
            if vida_1 > vida_2:
                vencedor = 1
            else:
                vencedor = 2
        else:
            moedas_1 = self.jogadores[0].contadores['moeda']
            moedas_2 = self.jogadores[1].contadores['moeda']
            if moedas_1 > moedas_2:
                vencedor = 1
            elif moedas_2 > moedas_1:
                vencedor = 2
            else:
                vencedor = 0

        self.resultado = (vencedor, 'eliminação')

    def update(self, delta_tempo, teclas, elapsed, apertadas=()):
        if self.resultado is not None:
            return

        for jogador in self.jogadores: 
            jogador.update(delta_tempo, teclas, self.arena)
        
        for tipo in self.itens.update(delta_tempo):
            if (self.audio): self.audio.tocar(SOM_COLETA.get(tipo, "pickup"))

        if(not self.morte_subita):
            self.tempo_restante = max(0, self.tempo_restante - elapsed)
            self.resultado = decide_winner(self.jogadores, self.tempo_restante)
            if self.resultado is not None:
                return

        #Combate
        acertos = []

        jogador_1 = self.jogadores[0]
        jogador_2 = self.jogadores[1]

        #Jogador 1 ataca o jogador 2
        if jogador_1.controles.ataque in apertadas:
            tipo, acertou = self.combate.atacar(jogador_1, jogador_2, self.arena)
            if (tipo is not None and self.audio):
                self.audio.tocar(tipo)
            if acertou:
                acertos.append(jogador_2)

        #Jogador 2 acerta o jogador 1
        if jogador_2.controles.ataque in apertadas:
            tipo, acertou = self.combate.atacar(jogador_2, jogador_1, self.arena)
            if (tipo is not None and self.audio):
                self.audio.tocar(tipo)
            if acertou:
                acertos.append(jogador_1)

        acertos_flechas = self.combate.update(delta_tempo, self.arena, self.jogadores)
        for alvo in acertos_flechas:
            acertos.append(alvo)

        for alvo in acertos:
            alvo.receber_dano()
            if (self.audio):
                self.audio.tocar('golpe')
        self.encerrar_por_eliminacao()

    def draw(self, superficie):
        superficie.fill(CORES.fundo)
        self.arena.draw(superficie)
        self.itens.draw(superficie)

        for jogador in self.jogadores:
            jogador.draw(superficie)
            
        self.combate.draw(superficie)

        self.painel.draw(superficie, self.jogadores, self.tempo_restante, self.morte_subita)