"""Coletáveis geométricos, geração aleatória e coleta por contato."""
import random
import pygame
from settings import COLETAVEIS, CORES
from graphics import item_sprite
import math

AMPLITUDE_FLUTUACAO = 4
VELOCIDADE_FLUTUACAO = 3

# FUNCOES PROVISORIAS ANTES DE ADICIONAR OS SPRITES (MUDAR FUNCOES DEPOIS)
def desenhar_moeda(superficie, x, y):
    imagem_moeda = item_sprite('moeda')
    superficie.blit(imagem_moeda, imagem_moeda.get_rect(center=(x, y)))

def desenhar_espada(superficie, x, y):
    imagem_espada = pygame.transform.scale(item_sprite('espada'), (COLETAVEIS.tamanho, COLETAVEIS.tamanho))
    superficie.blit(imagem_espada, imagem_espada.get_rect(center=(x, y)))

def desenhar_arco(superficie, x, y):
    imagem_arco = pygame.transform.scale(item_sprite('arco'), (COLETAVEIS.tamanho, COLETAVEIS.tamanho))
    superficie.blit(imagem_arco, imagem_arco.get_rect(center=(x, y)))



# Tipo -> função
DESENHOS = {
    'moeda': desenhar_moeda,
    'espada': desenhar_espada,
    'arco': desenhar_arco
}



class Collectible:
    def __init__(self, tipo, posicao):
        self.tipo = tipo
        self.retangulo = pygame.Rect(0, 0, COLETAVEIS.tamanho, COLETAVEIS.tamanho)
        self.retangulo.center = posicao
        self.fase = random.uniform(0, 2 * math.pi)

    
    def draw(self, superficie):
        x, y  = self.retangulo.center
        segundos = pygame.time.get_ticks()/1000
        y += round(math.sin(segundos*VELOCIDADE_FLUTUACAO + self.fase) * AMPLITUDE_FLUTUACAO) 
        DESENHOS[self.tipo](superficie, x, y)



class Intervalo:
    def __init__(self, duracao):
        self.duracao = duracao
        self.tempo = 0.0
        
        
    def passou(self, delta_tempo):
        self.tempo += delta_tempo
        if (self.tempo < self.duracao):
            return False
        
        self.tempo -= self.duracao
        return True



class ItemManager:
    def __init__(self, arena, jogadores):
        self.arena = arena
        self.jogadores = jogadores
        self.itens = []
        self.cronometro = {
            "moedas": Intervalo(COLETAVEIS.moedas.intervalo_spawn),
            "armas" : Intervalo(COLETAVEIS.armas.intervalo_spawn)
        }
        
        for _ in range(COLETAVEIS.moedas.iniciais): self._spawn('moeda')
        for tipo in COLETAVEIS.armas.tipos: self._spawn(tipo)


    def _spawn(self, tipo):
        posicao = self.arena.free_position(self.jogadores, self.itens)
        if posicao is not None: 
            self.itens.append(Collectible(tipo, posicao))


    def _contar(self, tipo):
        return sum(item.tipo == tipo for item in self.itens)
    
    
    def _contar_armas(self):
        return sum(item.tipo in COLETAVEIS.armas.tipos for item in self.itens)


    def _gerar_itens(self, delta_tempo):
        moeda_pronta = self.cronometro["moedas"].passou(delta_tempo)
        arma_pronta  = self.cronometro["armas"].passou(delta_tempo)

        if (moeda_pronta and self._contar("moeda") < COLETAVEIS.moedas.maximo):
            self._spawn("moeda")
            
        if (arma_pronta and self._contar_armas() < COLETAVEIS.armas.maximo):
            self._spawn(random.choice((COLETAVEIS.armas.tipos)))


    def _quem_coleta(self, item):
        
        candidatos = [jogador for jogador in self.jogadores if jogador.retangulo.colliderect(item.retangulo)]
        if (not candidatos): 
            return None
        # Escolhe um aleatorio caso ocorra um empate
        random.shuffle(candidatos)
        return min(candidatos, key=lambda jogador: jogador.posicao.distance_squared_to(item.retangulo.center))


    def _coletar(self):
        coletados = []
        for item in self.itens[:]:
            jogador = self._quem_coleta(item)
            if (jogador is not None and jogador.collect(item.tipo)):
                self.itens.remove(item)
                coletados.append(item.tipo)
        return coletados


    # Update retorna o que foi coletado
    def update(self, delta_tempo):
        self._gerar_itens(delta_tempo)
        return self._coletar()


    def draw(self, superficie):
        for item in self.itens: item.draw(superficie)