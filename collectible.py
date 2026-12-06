"""Coletáveis geométricos, geração aleatória e coleta por contato."""
import random
import pygame
from settings import COLETAVEIS, CORES


class Collectible:
    def __init__(self, tipo, posicao):
        self.tipo = tipo
        self.retangulo = pygame.Rect(0, 0, COLETAVEIS.tamanho, COLETAVEIS.tamanho)
        self.retangulo.center = posicao
    
    def draw(self, superficie):
        x, y = self.retangulo.center
        if self.tipo == 'moeda':
            pygame.draw.circle(superficie, CORES.dourado, (x, y), 8)
        elif self.tipo == 'espada':
            pygame.draw.rect(superficie, CORES.prateado, (x - 4, y - 11, 8, 22))
        else:
            pygame.draw.circle(superficie, CORES.marrom, (x, y), 9)


class ItemManager:
    def __init__(self, arena, jogadores):
        self.arena = arena
        self.jogadores = jogadores
        self.itens = []
        self.tempo_moedas = 0.0
        self.tempo_armas = 0.0
        for _ in range(COLETAVEIS.moedas.iniciais):
            self.spawn('moeda')
        self.spawn('espada')
        self.spawn('arco')

    def spawn(self, tipo):
        posicao = self.arena.free_position(self.jogadores, self.itens)
        if posicao is not None:
            self.itens.append(Collectible(tipo, posicao))

    def contar(self, tipo):
        return sum(item.tipo == tipo for item in self.itens)

    def gerar_itens(self, delta_tempo):
        self.tempo_moedas += delta_tempo
        self.tempo_armas += delta_tempo

        if (self.tempo_moedas >= COLETAVEIS.moedas.intervalo_spawn):
            self.tempo_moedas -= COLETAVEIS.moedas.intervalo_spawn
            if (self.contar('moeda') < COLETAVEIS.moedas.maximo): self.spawn('moeda')

        if (self.tempo_armas >= COLETAVEIS.armas.intervalo_spawn):
            self.tempo_armas -= COLETAVEIS.armas.intervalo_spawn
            if (len(self.itens) - self.contar('moeda') < COLETAVEIS.armas.maximo): self.spawn(random.choice(('espada', 'arco')))

    def coletar(self):
        coletados = []
        for item in self.itens[:]:
            candidatos = [jogador for jogador in self.jogadores if jogador.retangulo.colliderect(item.retangulo)]
            if (not candidatos): continue
            # Se ambos encostarem no mesmo frame, apenas um coleta
            random.shuffle(candidatos)
            vencedor = min(candidatos, key=lambda jogador: jogador.posicao.distance_squared_to(item.retangulo.center))
            if (vencedor.collect(item.tipo)):
                self.itens.remove(item)
                coletados.append(item.tipo)
        return coletados

    # Update retorna o que foi coletado
    def update(self, delta_tempo):
        self.gerar_itens(delta_tempo)
        return self.coletar()

    def draw(self, superficie):
        for item in self.itens:
            item.draw(superficie)