import os
import pygame
from configuracao import PASTA_IMAGENS


def carregar_imagem(nome, tamanho_alternativo=(32, 32)):
    """Carrega uma imagem de assets/images.

    Se o arquivo não existir, devolve um quadrado magenta do tamanho indicado,
    para o jogo continuar rodando sem a arte.
    Só chamar depois de pygame.display.set_mode().
    """
    caminho = os.path.join(PASTA_IMAGENS, nome)
    try:
        return pygame.image.load(caminho).convert_alpha()
    except (FileNotFoundError, pygame.error):
        imagem = pygame.Surface(tamanho_alternativo)
        imagem.fill((255, 0, 255))
        return imagem


# Moldes para quando houver sons e músicas (importar PASTA_SONS e PASTA_MUSICAS):
# som = pygame.mixer.Sound(os.path.join(PASTA_SONS, "som.wav"))
# pygame.mixer.music.load(os.path.join(PASTA_MUSICAS, "musica.mp3"))