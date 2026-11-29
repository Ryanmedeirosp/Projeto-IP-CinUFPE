# classes/jogador.py
# Dono: Tiago
# Núcleo do jogador
# Avisar a equipe antes de mudar qualquer assinatura.
import pygame
from configuracao import VELOCIDADE_JOGADOR, RAIO_JOGADOR, ALTURA, LARGURA


class Jogador(pygame.sprite.Sprite):
    def __init__(self, pos, controles, oponente=None):
        super().__init__()

        self.controles = controles
        self.velocidade = VELOCIDADE_JOGADOR

        # Atributos
        self.pos = pygame.math.Vector2(pos)  
        self.direcao = pygame.math.Vector2(1, 0)   # Direcao inicial
        self.radius = RAIO_JOGADOR
        self.vida = None
        self.classe = None    # Guerreiro, Arqueiro ou Tanque
        self.arma = None      # Arma; None = punhos
        self.estado = None    # Estado do Jogador
        self.oponente = oponente
        
        # Linha de visao (DEBUGGING)
        self.extra = 8
        
        # Rect que envolve circulo
        self.rect = pygame.Rect(0, 0, 2 * self.radius, 2 * self.radius)
        self.rect.center = (round(self.pos.x), round(self.pos.y))
            
            
           
            
            
            
    def update(self, dt):
        
        ds = self._deslocamento()
        self.pos += ds * self.velocidade * dt
        
        # Manter o player dentro da janela
        self.pos.x = max(self.radius, min(self.pos.x, LARGURA - self.radius))
        self.pos.y = max(self.radius, min(self.pos.y, ALTURA - self.radius))

        # Atualizar o centro do circulo
        self.rect.center = (round(self.pos.x), round(self.pos.y))
        
        # Direcao
        self._atualizar_direcao()
        
        
    
    def _deslocamento(self):
        
        # Movimentacao
        teclas = pygame.key.get_pressed()
        cima, baixo, esquerda, direita = self.controles
        
        # Deslocamento
        dx = teclas[direita] - teclas[esquerda]
        dy = teclas[baixo]   - teclas[cima]
        
        ds = pygame.Vector2(dx, dy)
        
        # Normalizar
        if (ds.length_squared() > 0):
            ds = ds.normalize()
        
        return ds
    
    
    def _atualizar_direcao(self):
        
        if (self.oponente is None):
            return
        
        dif = self.oponente.pos - self.pos
        if (dif.length_squared() > 0):
            self.direcao = dif.normalize()

    
    def draw(self, tela):
        centro = (round(self.pos.x), round(self.pos.y))
        pygame.draw.circle(tela, (255, 0, 0), centro, self.radius)

        if (self.extra):
            ponta = self.pos + self.direcao * (self.radius + self.extra)
            espessura = 3
            ponta = (round(ponta.x), round(ponta.y))
            pygame.draw.line(tela, (0, 0, 255), centro, ponta, espessura)
        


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
