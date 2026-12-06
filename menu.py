"""MENU PRINCIPAL E PAUSA"""
from dataclasses import dataclass
import pygame
from settings import TELA, CORES, MENUS, TECLAS, RESULTADO, CREDITOS, PAINEL
from graphics import text

@dataclass
class Opcao:
    """Um botão do menu: o texto que aparece e o identificador da ação que o App executa."""
    rotulo: str
    acao: str
    esquerda: str | None =  None    # ação ao apertar ←  (Para o volume)
    direita: str | None  =  None    # ação ao apertar →



class Tela():
    def __init__(self, fontes):
        self.fontes = fontes
    
    
    def ao_abrir(self):
        """Chamado toda vez que a tela passa ser a atual"""
    
    def tratar_evento(self, evento) -> str | None:
        return None

    def draw(self, superficie):
        raise NotImplementedError
    


class Menu(Tela):
    def __init__(self, fontes, titulo, opcoes, opaco=True, acao_esc=None, y_botoes=MENUS.y_primeiro_botao):
        super().__init__(fontes)
        self.titulo = titulo
        self.cor_titulo = CORES.dourado
        self.opcoes = opcoes
        self.acao_esc = acao_esc
        self.selecionada: int | None = 0   # None = nenhum botão
        self.botoes = [self._criar_botao(i, y_botoes) for i in range(len(opcoes))]
        self.veu = None if opaco else self._criar_veu()
        
        
    @staticmethod
    def _criar_botao(indice, y_primeiro):
        botao = pygame.Rect(0, 0, MENUS.largura_botao, MENUS.altura_botao)
        botao.center = (TELA.centro_x, y_primeiro + indice * MENUS.espaco_entre_botoes)
        return botao
    
    
    @staticmethod
    def _criar_veu():
        veu = pygame.Surface((TELA.largura, TELA.altura), pygame.SRCALPHA)
        veu.fill((0, 0, 0, MENUS.opacidade_veu))
        return veu.convert_alpha()
    
    
    def ao_abrir(self):
        self.selecionada = 0
        
        
    def _botao_em(self, posicao):
        # Retorna indice do botao selecionado
        for i, botao in enumerate(self.botoes):
            if (botao.collidepoint(posicao)): return i
        
        return None
    
    
    def tratar_evento(self, evento):
        if (evento.type == pygame.KEYDOWN): 
            return self._tratar_tecla(evento.key)

        if (evento.type == pygame.MOUSEMOTION):
            self.selecionada = self._botao_em(evento.pos)
        
        elif (evento.type == pygame.MOUSEBUTTONDOWN and evento.button == 1):
            indice = self._botao_em(evento.pos)
            if (indice is not None): 
                return self.opcoes[indice].acao
        
        return None
    
    
    def _mover_selecao(self, passo):
        if (self.selecionada is None):
            # Sem botão selecionado: ↓ começa pelo primeiro e ↑ pelo último
            self.selecionada = 0 if (passo > 0) else len(self.opcoes) - 1
        else:
            self.selecionada = (self.selecionada + passo) % len(self.opcoes)

    
    def _tratar_tecla(self, tecla):
        if   (tecla in TECLAS.cima):            self._mover_selecao(-1)
        elif (tecla in TECLAS.baixo):           self._mover_selecao(1)
        elif (tecla == pygame.K_ESCAPE):        return self.acao_esc
        
        elif (self.selecionada is not None):  
            opcao = self.opcoes[self.selecionada]
            if   (tecla in TECLAS.confirma):    return opcao.acao
            elif (tecla in TECLAS.esquerda):    return opcao.esquerda
            elif (tecla in TECLAS.direita):     return opcao.direita
        
        return None
    
    def draw(self, superficie):
        if (self.veu is None): superficie.fill(CORES.fundo)
        else: superficie.blit(self.veu, (0, 0))
        
        text(superficie, self.fontes['titulo'], self.titulo, self.cor_titulo, (TELA.centro_x, MENUS.y_titulo), 'center')
        for i, opcao in enumerate(self.opcoes):
            self._desenhar_botao(superficie, self.botoes[i], opcao, i == self.selecionada)
    
    
    def _desenhar_botao(self, superficie, botao, opcao, destacado):
        cor = CORES.botao_destaque if destacado else CORES.botao
        pygame.draw.rect(superficie, cor, botao, border_radius=MENUS.raio_borda)
        pygame.draw.rect(superficie, CORES.botao_borda, botao, MENUS.espessura_borda, border_radius=MENUS.raio_borda)
        text(superficie, self.fontes['media'], opcao.rotulo, CORES.texto, botao.center, 'center')


# Fim da partida: vencedor, motivo e placar    
class TelaResultado(Menu):
    def __init__(self, fontes):
        opcoes = [Opcao('Jogar novamente', 'reiniciar'), Opcao('Menu principal', 'menu')]
        super().__init__(fontes, '', opcoes, opaco=False, acao_esc='menu', y_botoes=RESULTADO.y_botoes)
        self.colunas = (TELA.centro_x - RESULTADO.desvio_colunas, TELA.centro_x + RESULTADO.desvio_colunas)
        self.motivo = ''
        self.jogadores = []
        
    
    def definir(self, jogo):
        vencedor, motivo = jogo.resultado
        self.titulo = f'Jogador {vencedor} venceu!' if (vencedor != 0) else 'Empate!'
        self.cor_titulo = jogo.jogadores[vencedor - 1].cor if (vencedor != 0) else CORES.dourado
        self.motivo = RESULTADO.motivos.get(motivo, motivo)
        self.jogadores = jogo.jogadores
        
    def draw(self, superficie):
        super().draw(superficie)
        text(superficie, self.fontes['media'], self.motivo, CORES.texto, (TELA.centro_x, RESULTADO.y_motivo), 'center')
        
        for jogador, x in zip(self.jogadores, self.colunas):
            text(superficie, self.fontes['media'], f'JOGADOR {jogador.numero}', jogador.cor, (x, RESULTADO.y_placar), 'center')
            for i, (tipo, rotulo, cor) in enumerate(PAINEL.contadores):
                y = RESULTADO.y_placar + RESULTADO.distancia_primeiro_contador + i * RESULTADO.passo_placar
                text(superficie, self.fontes['pequena'], f'{rotulo}: {jogador.contadores[tipo]}', cor, (x, y), 'center')
        

    
    
    
    
    

class Creditos(Tela):
    def tratar_evento(self, evento):
        # Qualquer tecla ou clique volta para o menu
        if (evento.type in (pygame.KEYDOWN, pygame.MOUSEBUTTONDOWN)): return 'menu'
        return None

    def draw(self, superficie):
        superficie.fill(CORES.fundo)
        text(superficie, self.fontes['titulo'], 'Créditos', CORES.dourado, (TELA.centro_x, CREDITOS.y_titulo), 'center')

        y = CREDITOS.y_primeira_linha
        for linha, tamanho, cor in CREDITOS.linhas:
            if (linha): text(superficie, self.fontes[tamanho], linha, cor, (TELA.centro_x, y), 'center')
            y += CREDITOS.passo_linha_media if (tamanho == 'media') else CREDITOS.passo_linha_pequena

        y_dica = TELA.altura - CREDITOS.margem_inferior
        text(superficie, self.fontes['pequena'], 'Pressione qualquer tecla para voltar', CORES.texto_apagado, (TELA.centro_x, y_dica), 'center')