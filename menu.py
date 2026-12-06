"""MENU PRINCIPAL E PAUSA"""

import pygame 
from settings import TELA, CORES
from graphics import text

# Placeholder, por favor alguém mudar depois
LINHAS_CREDITOS = [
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
    ('Músicas e efeitos gerados por código (tools/gerar_audio.py)', 'pequena', CORES.texto)
]



class Menu:
    def __init__(self, fontes, titulo, opcoes, opaco=True):
        self.fontes = fontes
        self.titulo = titulo
        self.opcoes = opcoes
        self.opaco = opaco
        self.selecionada = 0
        self.botoes = []
        for i in range(len(self.opcoes)):
            botao = pygame.Rect(0, 0, 300, 56)
            botao.center = (TELA.largura// 2, 300 + i*80)
            self.botoes.append(botao)
    
    # Mudar o texto do botao  (para o slider de volume)
    def definir_rotulo(self, indice, rotulo):
        self.opcoes[indice] = (rotulo, self.opcoes[indice][1])
    
    def escolha_evento(self, evento):
        # Escolher botao com teclas
        if evento.type == pygame.KEYDOWN:
            if evento.key in (pygame.K_UP, pygame.K_w):
                self.selecionada = (self.selecionada - 1) % len(self.opcoes)
            
            elif evento.key in (pygame.K_DOWN, pygame.K_s):
                self.selecionada = (self.selecionada + 1) % len(self.opcoes)
            
            elif evento.key in (pygame.K_RETURN, pygame.K_SPACE):
                return self.opcoes[self.selecionada][1]
        # Escolher botao com mouse
        elif evento.type == pygame.MOUSEMOTION:
            for i, botao in enumerate(self.botoes):
                if botao.collidepoint(evento.pos):
                    self.selecionada = i
        
        elif evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1:
            for i, botao in enumerate(self.botoes):
                if botao.collidepoint(evento.pos):
                    return self.opcoes[i][1]
        
        return None

    def formato(self, superficie):
        if self.opaco:
            superficie.fill(CORES.fundo)
        else:
            veu = pygame.Surface((TELA.largura, TELA.altura), pygame.SRCALPHA)
            veu.fill((0, 0, 0, 160)) 
            superficie.blit(veu, (0, 0))

        text(superficie, self.fontes['titulo'], self.titulo, CORES.dourado,
             (TELA.largura // 2, 170), 'center')

        for i, (rotulo, _) in enumerate(self.opcoes):
            botao = self.botoes[i]
            cor = CORES.botao_destaque if i == self.selecionada else CORES.botao
            pygame.draw.rect(superficie, cor, botao, border_radius=8)
            pygame.draw.rect(superficie, CORES.botao_borda, botao, 2, border_radius=8)
            text(superficie, self.fontes['media'], rotulo, CORES.texto, botao.center, 'center')
            
    

class Creditos:
    def __init__(self, fontes):
        self.fontes = fontes
    
    # Qualquer coisa volta pro menu    
    def escolha_evento(self, evento):
        
        if (evento.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN)): 
            return 'menu'
        return None
    
    def formato(self, superficie):
        superficie.fill(CORES.fundo)
        text(superficie, self.fontes["titulo"], "Créditos", CORES.dourado, (TELA.largura // 2, 110), "center")
        
        y = 200
        for linha, tamanho, cor in LINHAS_CREDITOS:
            if (linha): 
                text(superficie, self.fontes[tamanho], linha, cor, (TELA.largura // 2, y), 'center')
            y += 40 if (tamanho == "media") else 28
        
        text(superficie, self.fontes['pequena'], 'Pressione qualquer tecla para voltar', CORES.texto_apagado, (TELA.largura // 2, TELA.altura - 60), 'center')   