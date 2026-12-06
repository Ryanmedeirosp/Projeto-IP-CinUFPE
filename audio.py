from pathlib import Path
import pygame
from settings import SOM

PASTA_AUDIO = Path(__file__).resolve().parent / 'assets' / 'audio'

#Arquivos em ./assets/audio
ARQUIVOS_EFEITOS = {
    'moeda': 'coin.wav',
    'pickup': 'pickup.wav', 
    'espada': 'sword.wav',
    'arco': 'bow.wav', 
    'golpe': 'hit.wav', 
    'vitoria': 'victory.wav'
}
ARQUIVOS_MUSICAS = {
    'menu': 'menu_music.wav', 
    'batalha': 'battle_music.wav'
}



class Audio:
    def __init__(self):
        self.volume = SOM.volume_inicial
        self.efeitos = {}
        self.atual = None # Musica tocando no momento
        
        if (not pygame.mixer.get_init()): return
        
        for nome, arquivo in ARQUIVOS_EFEITOS.items():
            try:
                self.efeitos[nome] = pygame.mixer.Sound(str(PASTA_AUDIO / arquivo))
            except (pygame.error, OSError): pass     # Código não para se estiver faltando áudio
        
        self.definir_volume(self.volume)
    
    
    def definir_volume(self, volume):
        # Volume sempre entre 0 e 1
        self.volume = max(0.0, min(1.0, volume))    
        
        if (not pygame.mixer.get_init()): return
        
        for efeito in self.efeitos.values():
            efeito.set_volume(self.volume * SOM.fator_efeitos)
        pygame.mixer_music.set_volume(self.volume * SOM.fator_musica)
        
    def musica(self, nome: str):
        # Nao toca a mesma musica e nao toca sem mixer
        if (not pygame.mixer.get_init() or self.atual == nome): return
        
        if (nome is None):
            pygame.mixer_music.stop()
            self.atual = None
            return
        
        try:
            pygame.mixer_music.load(str(PASTA_AUDIO / ARQUIVOS_MUSICAS[nome]))
            pygame.mixer_music.play(-1, fade_ms=500)
            self.atual = nome
        except (pygame.error, OSError, KeyError): pass
        
    
    def tocar(self, nome):
        if (nome in self.efeitos):
            self.efeitos[nome].play()







