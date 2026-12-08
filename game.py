"""Integra os sistemas do primeiro checkpoint."""
from settings import CORES, CONTROLES, PARTIDA, TELA
from arena import Arena
from player import Player
from collectible import ItemManager
from hud import HUD
from weapon import Combat
from graphics import text
import pygame

SOM_COLETA = {'moeda': 'moeda'}


def decide_winner(jogadores, tempo_restante):
    # A partida ainda está acontecendo
    if tempo_restante > 0:
        return None

    vida_1 = jogadores[0].vida
    vida_2 = jogadores[1].vida

    if vida_1 > vida_2:
        return (1, 'tempo')

    elif vida_2 > vida_1:
        return (2, 'tempo')

    moedas_1 = jogadores[0].contadores['moeda']
    moedas_2 = jogadores[1].contadores['moeda']

    if moedas_1 > moedas_2:
        return (1, 'tempo')

    elif moedas_2 > moedas_1:
        return (2, 'tempo')

    else:
        return (0, 'tempo')


class Game:
    tempo_parado=0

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
        self.fontes = fontes
        self.resultado = None  # (vencedor, motivo) ; 0 = empate
        self.tempo_restante = PARTIDA.duracao
        self.morte_subita = morte_subita
        self.tempo_parado = 0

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

        elif self.morte_subita:
            vencedor = 0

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

    def iniciar_morte_subita(self):
        """Continua a mesma partida (moedas, armas e itens no chão ficam); só a vida muda."""
        self.morte_subita = True
        self.resultado = None
        self.tempo_parado = 2.0

        # Recomeço justo: sem flechas no ar e cada jogador no seu canto
        self.combate.projeteis.clear()
        self.combate.golpes.clear()
        for jogador, inicio in zip(self.jogadores, self.arena.posicoes_iniciais):
            jogador.vida = 1
            jogador.recarga = 0.0
            jogador.tempo_efeito_dano = 0.0
            jogador.posicao = pygame.Vector2(inicio)
            jogador.sincronizar_retangulo()


    def update(self, delta_tempo, teclas, elapsed, apertadas=()):
        if self.resultado is not None:
            return

        if (self.tempo_parado > 0):
            self.tempo_parado = max(0, self.tempo_parado - elapsed)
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
        if (self.tempo_parado > 0):
            centro = (TELA.centro_x, TELA.altura // 2)
            faixa = pygame.Surface((TELA.largura, 130), pygame.SRCALPHA) #faixa central
            faixa.fill((0, 0, 0, 170))                      
            superficie.blit(faixa, (0, centro[1] - 65))
            text(superficie, self.fontes['titulo'], 'MORTE SÚBITA!', CORES.vermelho, centro, 'center') #texto