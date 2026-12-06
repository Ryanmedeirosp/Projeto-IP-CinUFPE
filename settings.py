from dataclasses import dataclass, field
import pygame


@dataclass(frozen=True)
class ConfigTela:
    largura: int = 960
    altura: int = 720
    fps: int = 60
    dt_maximo: float = 0.05
    resolucoes: tuple = ((960, 720), (800, 600), (1024, 768), (1280, 960))


@dataclass(frozen=True)
class ConfigArena:
    tamanho_celula: int = 36 
    colunas: int = 25
    linhas: int = 15
    x: int = 30                      # canto superior esquerdo
    y: int = 104
    inicio_jogador1: tuple = (1, 7)  # tile (coluna, linha)
    inicio_jogador2: tuple = (23, 7)


@dataclass(frozen=True)
class ConfigJogador:
    velocidade: int = 190
    tamanho: int = 24


@dataclass(frozen=True)
class ConfigMoedas:
    intervalo_spawn: float = 2.0
    maximo: int = 12
    iniciais: int = 6


@dataclass(frozen=True)
class ConfigArmas:
    intervalo_spawn: float = 5.0
    maximo: int = 4
    tipos: tuple = ('espada', 'arco')


@dataclass(frozen=True)
class ConfigPartida:
    duracao: float = 60.0


@dataclass(frozen=True)
class ConfigColetaveis:
    tamanho: int = 24
    distancia_minima_spawn: int = 36
    # Grupos dentro de grupos
    moedas: ConfigMoedas = field(default_factory=ConfigMoedas)
    armas: ConfigArmas = field(default_factory=ConfigArmas)

    @property
    def tipos(self):
        # Tupla com todos os tipos de coletaveis    
        return ('moeda',) + self.armas.tipos
    

@dataclass(frozen=True)
class ConfigSom:
    volume_inicial: float = 0.5
    passo_volume: float = 0.1
    fator_musica: float = 0.55
    fator_efeitos: float = 0.8


@dataclass(frozen=True)
class Cores:
    vermelho: tuple = (220, 62, 65)
    azul: tuple = (62, 130, 231)
    dourado: tuple = (242, 192, 73)
    prateado: tuple = (198, 204, 212)
    marrom: tuple = (190, 125, 65)
    fundo: tuple = (21, 23, 27)
    chao: tuple = (40, 43, 49)
    parede: tuple = (120, 126, 137)
    texto: tuple = (233, 235, 239)
    painel: tuple = (17, 19, 22)
    borda_painel: tuple = (111, 91, 55)
    botao: tuple = (53, 49, 43)
    botao_destaque: tuple = (104, 79, 39)
    botao_borda: tuple = (119, 101, 69)
    texto_apagado: tuple = (167, 158, 141)


@dataclass(frozen=True)
class Controles:
    cima: int
    baixo: int
    esquerda: int
    direita: int
    ataque: int

@dataclass(frozen=True)
class ConfigCombate:
    vida_max: int = 6
    dano: int = 1
    recarga: float = 1.0
    usos_arma: int = 3
    alcance_espada: int = 58
    cos_cone: float = 0.6428 #Cone de 100 graus no qual a espada atacará
    duracao_golpe: float = 0.16
    velocidade_flecha: int = 420
    duracao_flecha: float = 1.4

# Instâncias utilizadas pelo restante do projeto
TELA = ConfigTela()
ARENA = ConfigArena()
JOGADOR = ConfigJogador()
COLETAVEIS = ConfigColetaveis()
PARTIDA = ConfigPartida()
SOM = ConfigSom()
CORES = Cores()

COMBATE = ConfigCombate()

CONTROLES = {
    "WASD": Controles(pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d, pygame.K_f),
    "SETAS": Controles(pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_RETURN),

}