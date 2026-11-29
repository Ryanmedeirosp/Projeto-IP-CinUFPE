# classes/arma.py
# Dono: Daniel
# Classe base das armas


class Arma:
    def __init__(self):
        self.usos = 0

    @property
    def quebrou(self):
        """True quando a arma acabou (usos ou limite de 45 s)."""
        return False

    def ao_apertar(self, jogador):
        """O botão de acao foi apertado."""
        pass

    def ao_soltar(self, jogador, tempo_segurado):
        """O botão foi solto depois de tempo_segurado segundos."""
        pass

    def ao_carga_completa(self, jogador):
        """O botao segurado chegou a carga cheia."""
        pass

    def update(self, dt):
        pass

    def draw(self, tela):
        pass
