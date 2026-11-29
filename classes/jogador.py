# classes/jogador.py
# Dono: Tiago
# Núcleo do jogador
# Avisar a equipe antes de mudar qualquer assinatura.

import pygame
from configuracao import VELOCIDADE_JOGADOR, TAMANHO_JOGADOR


class Jogador(pygame.sprite.Sprite):
    def __init__(self, posicao, controles):
        super().__init__()

        self.controles = controles
        self.velocidade = VELOCIDADE_JOGADOR

        # Atributos
        self.posicao = pygame.Vector2(posicao)  
        self.vida = None      
        self.classe = None    # Guerreiro, Arqueiro ou Tanque
        self.arma = None      # Arma; None = punhos
        self.estado = None    # Estado do Jogador
        self.oponente = None  

        # Teste
        self.image = pygame.Surface((32, 32))
        self.image.fill((255, 0, 0))

        self.rect = pygame.Rect(posicao[0], posicao[1], TAMANHO_JOGADOR, TAMANHO_JOGADOR)

    # Código atual: será substituído por atualizar(dt) no D2.
    def update(self, dt):
        """Movimento, botão de ação, arma e estados (D2 e D3)."""
        cima, baixo, esquerda, direita = self.controles
        teclas = pygame.key.get_pressed()

        if teclas[cima]:
            self.rect.y -= self.velocidade
        if teclas[baixo]:
            self.rect.y += self.velocidade
        if teclas[esquerda]:
            self.rect.x -= self.velocidade
        if teclas[direita]:
            self.rect.x += self.velocidade

    def draw(self, tela):
        pass

    def atordoar(self, duracao):
        """Chamado por aplicar_golpe (Pedro)."""
        pass

    def empurrar(self, direcao, distancia):
        """Chamado por aplicar_golpe (Pedro)."""
        pass

    def curar(self, quantidade):
        pass

    def pegar_arma(self, arma):
        pass
