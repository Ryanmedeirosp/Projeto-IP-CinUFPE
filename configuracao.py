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