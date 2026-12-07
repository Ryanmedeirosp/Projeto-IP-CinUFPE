from dataclasses import asdict
import pygame
from settings import TELA, SOM, FONTES, APP
from arena import Arena
from game import Game
from menu import Menu, Opcao, Creditos, TelaResultado
from audio import Audio
from graphics import player_sprite


class App:
    def __init__(self):
        pygame.mixer.pre_init(SOM.frequencia, SOM.formato, SOM.canais, SOM.buffer)
        pygame.init()
        pygame.display.set_caption(APP.titulo_janela)
        self.janela = pygame.display.set_mode((TELA.largura, TELA.altura))
        pygame.display.set_icon(player_sprite(1))
        self.relogio = pygame.time.Clock()
        self.fontes = {nome: pygame.font.Font(None, tamanho) for nome, tamanho in asdict(FONTES).items()}

        self.audio = Audio()
        self.arena = Arena() 
        self.opcao_volume = Opcao(self._rotulo_volume(), 'volume_ciclo', esquerda='volume_menos', direita='volume_mais')
        self.telas = self._criar_telas()
        self.jogo = Game(self.fontes, self.audio, self.arena)
        self.apertadas = set()   # teclas apertadas neste quadro (os ataques usam)
        self.estado = 'menu'   # menu, opcoes, creditos, jogo, pausa, resultado ou sair
        self._ir_para('menu')

    def _criar_telas(self):
        return {
            'menu': Menu(self.fontes, "AssaCIn's Creed", [Opcao("Jogar", "jogo"), Opcao("Opções", "opcoes"), Opcao("Créditos", "creditos"), Opcao("Sair", "sair")]),
            'opcoes': Menu(self.fontes, "Opções", [self.opcao_volume, Opcao("Voltar", "menu")], acao_esc='menu'),
            'pausa': Menu(self.fontes, "Pausado", [Opcao("Continuar", "continuar"), Opcao("Reiniciar", "reiniciar"), Opcao("Menu principal", "menu")], opaco=False, acao_esc='continuar'),
            'resultado': TelaResultado(self.fontes),
            'creditos': Creditos(self.fontes),
        }

    def _rotulo_volume(self):
        return f'Volume: {round(self.audio.volume * 100)}%'

    def _mudar_volume(self, passo):
        self.audio.definir_volume(round(self.audio.volume + passo, 2))
        self.opcao_volume.rotulo = self._rotulo_volume()
        self.audio.tocar('moeda')   # som de teste do novo volume

    def _ir_para(self, estado):
        self.estado = estado
        
        tela = self.telas.get(estado)
        if (tela is not None): tela.ao_abrir()
        
        if (estado in APP.musica_por_estado):
            self.audio.musica(APP.musica_por_estado[estado]) 

    def _modo_morte_subita(self):
        self.jogo = Game(self.fontes, self.audio, self.arena, morte_subita=True)

    def _nova_partida(self):
        self.jogo = Game(self.fontes, self.audio, self.arena)
        self._ir_para('jogo')

    def _terminar_partida(self):
        self.telas['resultado'].definir(self.jogo)
        self.audio.tocar('vitoria')
        self._ir_para('resultado')

    def _executar_acao(self, acao):
        if (acao is None): return

        if (acao in ('jogo', 'reiniciar')): self._nova_partida()
        elif (acao == 'continuar'): self._ir_para('jogo')
        elif (acao == 'sair'): self.estado = 'sair'
        elif (acao in self.telas): self._ir_para(acao)   # 'menu', 'opcoes', 'creditos'
        elif (acao == 'volume_mais'): self._mudar_volume(SOM.passo_volume)
        elif (acao == 'volume_menos'): self._mudar_volume(-SOM.passo_volume)
        elif (acao == 'volume_ciclo'):
            # Enter ou clique: sobe um passo e volta para 0% depois de 100%
            self._mudar_volume(-1.0 if (self.audio.volume >= 1.0) else SOM.passo_volume)

    def _tratar_evento(self, evento):
        if (self.estado == 'sair'): return

        if (evento.type == pygame.QUIT): self.estado = 'sair'
        elif (self.estado == 'jogo'):
            if (evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE): self._ir_para('pausa')
            elif (evento.type == pygame.KEYDOWN): self.apertadas.add(evento.key)
        else: self._executar_acao(self.telas[self.estado].tratar_evento(evento))

    def _atualizar(self, delta_tempo, elapsed):
        if (self.estado != 'jogo'): return

        self.jogo.update(delta_tempo, pygame.key.get_pressed(), elapsed, self.apertadas)
        if (self.jogo.resultado is not None): 
            if (self.jogo.resultado[0] == 0):   
                self._modo_morte_subita() #entra no modo morte subita
            else:
                self._terminar_partida()

    def _desenhar(self):
        if (self.estado in APP.estados_com_jogo): self.jogo.draw(self.janela)   # na pausa e no resultado, a partida fica ao fundo
        if (self.estado != 'jogo'): self.telas[self.estado].draw(self.janela)

    def run(self):
        while (self.estado != 'sair'):
            elapsed = self.relogio.tick(TELA.fps) / 1000
            delta_tempo = min(elapsed, TELA.dt_maximo)
            self.apertadas.clear()
            for evento in pygame.event.get(): self._tratar_evento(evento)

            if (self.estado == 'sair'): break
            self._atualizar(delta_tempo, elapsed)
            self._desenhar()
            pygame.display.flip()
        pygame.quit()


if (__name__ == '__main__'): App().run()