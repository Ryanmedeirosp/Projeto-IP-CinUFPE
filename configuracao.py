import os

# Tela
TITULO_JOGO = "AssaCIn's Creed"
LARGURA = 1024
ALTURA = 640
FPS = 60
# Atributos do jogador (LUCAS MUDAR DEPOIS)
VELOCIDADE_JOGADOR = 200    # px/s
RAIO_JOGADOR = 18        # px

# Cores
BRANCO = (255, 255, 255)
PRETO = (0, 0, 0)
VERMELHO = (255, 0, 0)
AZUL = (0, 0, 255)
VERDE = (0, 255, 0)

# Caminhos de arquivos
DIRETORIO_PRINCIPAL = os.path.dirname(__file__)
PASTA_ASSETS = os.path.join(DIRETORIO_PRINCIPAL, "assets")
PASTA_IMAGENS = os.path.join(PASTA_ASSETS, "images")
PASTA_SONS = os.path.join(PASTA_ASSETS, "sounds")
PASTA_MUSICAS = os.path.join(PASTA_ASSETS, "music")

# ---------------------------------------------------------------------------
# Bloco do Ryan: arena, colisão, itens no chão, bônus e surgimento
# (GDD seções 5 e 10, Apêndice A). Valores [P] = provisórios.
# ---------------------------------------------------------------------------

# Regras de mapa (GDD 5.3)
FOLGA_MINIMA_OBSTACULOS = 100        # px entre obstáculos e entre obstáculo e parede
DISTANCIA_MIN_PONTO_OBSTACULO = 48   # px de cada ponto de surgimento a qualquer obstáculo
FATOR_SEPARACAO_JOGADORES = 0.5      # fração da sobreposição desfeita por quadro [P]

# Mapa 1 (GDD 5.1): (x, y, largura, altura)
MAPA_1_OBSTACULOS = [
    (480, 260, 64, 120),   # pilar central
    (240, 120, 64, 120),   # superior esquerdo
    (720, 120, 64, 120),   # superior direito
    (240, 400, 64, 120),   # inferior esquerdo
    (720, 400, 64, 120),   # inferior direito
]
MAPA_1_PONTOS_SURGIMENTO = [
    (150, 120), (150, 320), (150, 520), (380, 180), (380, 460), (400, 320),
    (874, 120), (874, 320), (874, 520), (644, 180), (644, 460), (624, 320),
    (512, 100), (512, 540),
]
MAPA_1_INICIOS = [(100, 320), (924, 320)]

# Itens no chão (GDD 10)
RAIO_COLETA = 40                     # px do centro do item
TIPOS_ARMA = ("espada", "escudo", "arco")
TIPOS_COLETAVEL = ("coracao_vermelho", "coracao_verde", "velocidade", "pocao")
TEMPO_APARICAO_ARMA = 1.0            # s em que a arma ainda não pode ser pega
INTERVALO_PISCADA_ITEM = 0.15        # s entre acender e apagar ao piscar [P]

ARMAS_PRIMEIRA_LEVA_TEMPO = 8.0      # s
ARMAS_PRIMEIRA_LEVA_QUANTIDADE = 4   # dois pares espelhados
ARMAS_INTERVALO = 6.0                # s
ARMAS_PRIMEIRA = 14.0                # s
ARMAS_MAXIMO = 6
ARMA_VIDA_NO_CHAO = 30.0             # s
ARMA_PISCA = 5.0                     # s finais piscando

ITENS_INTERVALO = 12.0               # s
ITENS_PRIMEIRO = 12.0                # s
ITENS_MAXIMO = 3
PESOS_ITENS = {"coracao_vermelho": 2, "coracao_verde": 1, "velocidade": 3, "pocao": 3}
ITEM_VIDA = 10.0                     # s
ITEM_PISCA = 3.0                     # s finais piscando
ITEM_CONVERSAO = 1.5                 # s restantes em que o coração vermelho vira verde

CURA_CORACAO_VERMELHO = 15           # PV
CURA_CORACAO_VERDE = 40              # PV

DISTANCIA_MIN_SURGIMENTO = 200       # px dos dois jogadores
DIFERENCA_MAX_CHEGADA = 0.4          # s entre os tempos de chegada dos dois
ATORDOAMENTO_PEGADA_SIMULTANEA = 0.3 # s

# Bônus (GDD 10)
BONUS_VELOCIDADE_MULT = 1.25
BONUS_VELOCIDADE_MULT_CADENCIA = 0.75
BONUS_VELOCIDADE_DURACAO = 8.0       # s
POCAO_MULT = 1.3
POCAO_DURACAO = 10.0                 # s

# Desenho provisório (formas coloridas até a arte ficar pronta)
COR_OBSTACULO = (90, 80, 70)
COR_OBSTACULO_BORDA = (40, 35, 30)
COR_PONTO_SURGIMENTO = (255, 255, 0)
CORES_ITENS = {
    "coracao_vermelho": (220, 30, 40),
    "coracao_verde": (40, 200, 60),
    "velocidade": (255, 210, 0),
    "pocao": (160, 60, 220),
    "espada": (200, 200, 210),
    "escudo": (150, 100, 50),
    "arco": (120, 80, 30),
}
TAMANHOS_ITENS = {                   # raio de desenho em px; o verde é maior (acessibilidade)
    "coracao_vermelho": 9,
    "coracao_verde": 14,
    "velocidade": 11,
    "pocao": 11,
    "espada": 14,
    "escudo": 14,
    "arco": 14,
}
