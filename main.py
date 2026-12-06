import pygame
from settings import TELA
from arena import Arena
from game import Game
from menu import Menu


class App:
    def __init__(self):
        pygame.init()
        pygame.display.set_caption("AssaCin's Creed - Checkpoint 1")
        self.janela = pygame.display.set_mode((TELA.largura, TELA.altura))
        self.arena = Arena()
        self.relogio = pygame.time.Clock()
        self.fontes = {'pequena': pygame.font.Font(None, 24), 'media': pygame.font.Font(None, 32), 'titulo': pygame.font.Font(None, 80)}
        self.menu = Menu(self.fontes, "AssaCIn's Creed", [("Jogar", "jogo"), ("Sair", "sair")])
        self.menu_pausa = Menu(self.fontes, "Pausado", [("Continuar", "continuar"), ("Reiniciar", "reiniciar"), ("Menu principal", "menu")], opaco=False)
        self.menu_resultado = None
        self.jogo = None
        self.estado = 'menu'
        self.audio = None

    def run(self):
        while self.estado != 'sair':
            elapsed = self.relogio.tick(TELA.fps) / 1000
            delta_tempo = min(elapsed, TELA.dt_maximo)
            
            for evento in pygame.event.get():
                if evento.type == pygame.QUIT:
                    self.estado = 'sair'
                
                elif self.estado == 'menu':
                    acao = self.menu.escolha_evento(evento)

                    if acao == 'jogo':
                        self.jogo = Game(self.fontes, self.audio, self.arena)
                        self.estado = 'jogo'
                    elif acao == 'sair':
                        self.estado = 'sair'

                elif self.estado == 'jogo' and evento.type == pygame.KEYDOWN:
                    if evento.key == pygame.K_ESCAPE:
                        self.menu_pausa.selecionada = 0
                        self.estado = 'pausa'

                elif self.estado == 'pausa':
                    if evento.type == pygame.KEYDOWN and evento.key == pygame.K_ESCAPE:
                        self.estado = 'jogo'      

                    else:
                        acao = self.menu_pausa.escolha_evento(evento)

                        if acao == 'continuar':
                            self.estado = 'jogo'
                        elif acao == 'reiniciar':
                            self.jogo = Game(self.fontes, self.audio, self.arena)
                            self.estado = 'jogo'
                        elif acao == 'menu':
                            self.estado = 'menu'

                elif self.estado == 'resultado':
                    acao = self.menu_resultado.escolha_evento(evento)

                    if acao == 'reiniciar':
                        self.jogo = Game(self.fontes, self.audio, self.arena)
                        self.estado = 'jogo'      
                    elif acao == 'menu':
                        self.estado = 'menu'
                        
            if self.estado == 'sair':
                break

            if self.estado == 'menu':
                self.menu.formato(self.janela)

            elif self.estado == 'jogo':
                self.jogo.update(delta_tempo, pygame.key.get_pressed(), elapsed)

                if self.jogo.resultado is not None:
                    vencedor, motivo = self.jogo.resultado

                    if vencedor == 0:
                        titulo = "Empate!"
                    else:
                        titulo = f"Jogador {vencedor} venceu!"

                    self.menu_resultado = Menu(self.fontes, titulo, [("Jogar novamente", "reiniciar"), ("Menu principal", "menu")])
                    self.estado = 'resultado'

                else:    
                    self.jogo.draw(self.janela)

            elif self.estado == 'pausa':
                self.jogo.draw(self.janela)       
                self.menu_pausa.formato(self.janela)

            elif self.estado == 'resultado':
                self.menu_resultado.formato(self.janela)

            pygame.display.flip()
        
        
        pygame.quit()




if __name__ == '__main__':
    App().run()