"""Configurações do jogo"""

from dataclasses import dataclass, field
import pygame


@dataclass(frozen=True)
class ConfigTela:
    largura: int = 960
    altura: int = 720
    fps: int = 60
    dt_maximo: float = 0.05
    resolucoes: tuple = ((960, 720), (800, 600), (1024, 768), (1280, 960))

    @property
    def centro_x(self):
        return self.largura // 2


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
    volume_inicial: float = 0.25
    passo_volume: float = 0.1
    fator_musica: float = 0.55
    fator_efeitos: float = 0.8
    # Formato do mixer
    frequencia: int = 44100
    formato: int = -16
    canais: int = 2
    buffer: int = 4096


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


# CORES precisa ser aqui, pq as outras classes usam cores como valor padrao
CORES = Cores()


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


@dataclass(frozen=True)
class ConfigFontes:
    # Tamanho de cada fonte; o App cria uma pygame.font.Font para cada nome
    pequena: int = 24
    media: int = 32
    titulo: int = 80


@dataclass(frozen=True)
class ConfigApp:
    titulo_janela: str = "AssaCIn's Creed"
    estados_com_jogo: tuple = ('jogo', 'pausa', 'resultado')   # estados em que a partida aparece na tela
    # Música de cada estado
    musica_por_estado: dict = field(default_factory=lambda: {
        'menu': 'menu', 'opcoes': None, 'creditos': 'menu', 'resultado': 'menu', 'jogo': 'batalha',
    })


@dataclass(frozen=True)
class ConfigPainel:
    """Posições e cores do HUD (contadores, cronômetro e legenda)."""
    colunas_x: tuple = (30, 560)         # onde começa o painel de cada jogador
    espaco_contador: int = 140           # distância horizontal entre dois contadores
    posicao_tempo: tuple = (340, 15)
    y_titulo: int = 14
    y_contadores: int = 52
    y_vida: int = 68
    y_linha: int = 88
    y_dica: int = 665
    y_legenda: int = 691
    x_rodape: int = 30
    cor_linha: tuple = (65, 68, 75)
    cor_legenda: tuple = (170, 175, 185)
    nomes_controles: tuple = ('WASD', 'SETAS')
    # (tipo, rótulo, cor) na ordem em que aparecem no painel
    contadores: tuple = (('moeda', 'Moedas', CORES.dourado), ('espada', 'Espadas', CORES.prateado), ('arco', 'Arcos', CORES.marrom))


@dataclass(frozen=True)
class ConfigMenus:
    largura_botao: int = 300
    altura_botao: int = 56
    y_primeiro_botao: int = 300
    espaco_entre_botoes: int = 80
    y_titulo: int = 170
    opacidade_veu: int = 160
    raio_borda: int = 8
    espessura_borda: int = 2


@dataclass(frozen=True)
class ConfigTeclasMenu:
    cima: tuple = (pygame.K_UP, pygame.K_w)
    baixo: tuple = (pygame.K_DOWN, pygame.K_s)
    esquerda: tuple = (pygame.K_LEFT, pygame.K_a)
    direita: tuple = (pygame.K_RIGHT, pygame.K_d)
    confirma: tuple = (pygame.K_RETURN, pygame.K_SPACE)


@dataclass(frozen=True)
class ConfigResultado:
    y_botoes: int = 480
    y_motivo: int = 225
    y_placar: int = 290                  # nome de cada jogador no placar
    distancia_primeiro_contador: int = 40
    passo_placar: int = 32               # distância vertical entre os contadores
    desvio_colunas: int = 200            # distância das duas colunas do placar até o centro da tela
    motivos: dict = field(default_factory=lambda: {'tempo': 'Fim do tempo', 'eliminação': 'Eliminação'})   # motivo de Game.resultado -> texto


@dataclass(frozen=True)
class ConfigCreditos:
    y_titulo: int = 110
    y_primeira_linha: int = 200
    passo_linha_media: int = 40
    passo_linha_pequena: int = 28
    margem_inferior: int = 60            # distância da dica "pressione qualquer tecla" até o fim da tela
    # Placeholder, por favor alguém mudar depois
    # (texto, fonte, cor) de cada linha; texto vazio = só um espaço
    linhas: tuple = (
        ('Equipe', 'media', CORES.dourado),
        ('Tiago Leal  ·  Pedro Arthur  ·  Davi Ferro', 'pequena', CORES.texto),
        ('Ryan Medeiros  ·  Daniel Barros  ·  Lucas Rangel', 'pequena', CORES.texto),
        ('', 'pequena', CORES.texto),
        ('Projeto de Introdução à Programação — CIn/UFPE 2026.2', 'pequena', CORES.texto_apagado),
        ('Feito em Python com Pygame', 'pequena', CORES.texto_apagado),
        ('', 'pequena', CORES.texto),
        ('Arte', 'media', CORES.dourado),
        ('Arena gerada por código (tools/generate_assets.py)', 'pequena', CORES.texto),
        ('', 'pequena', CORES.texto),
        ('Áudio', 'media', CORES.dourado),
        ('Músicas e efeitos gerados por código', 'pequena', CORES.texto),
    )


# Instâncias utilizadas pelo restante do projeto
TELA = ConfigTela()
ARENA = ConfigArena()
JOGADOR = ConfigJogador()
COLETAVEIS = ConfigColetaveis()
PARTIDA = ConfigPartida()
SOM = ConfigSom()
FONTES = ConfigFontes()
APP = ConfigApp()
PAINEL = ConfigPainel()
MENUS = ConfigMenus()
TECLAS = ConfigTeclasMenu()
RESULTADO = ConfigResultado()
CREDITOS = ConfigCreditos()
COMBATE = ConfigCombate()

CONTROLES = {
    "WASD": Controles(pygame.K_w, pygame.K_s, pygame.K_a, pygame.K_d, pygame.K_f),
    "SETAS": Controles(pygame.K_UP, pygame.K_DOWN, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_RETURN),
}