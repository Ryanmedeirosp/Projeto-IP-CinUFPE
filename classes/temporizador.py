# classes/temporizador.py
# Dono: Pedro
# Cronômetro baseado em dt.
# Avisar a equipe antes de mudar qualquer assinatura.


class Temporizador:
    def __init__(self, duracao):
        """tempo total em segundos."""
        self.duracao = duracao
        self.restante = duracao

    def update(self, dt):
        """Avança o cronômetro em dt segundos."""
        pass

    @property
    def terminou(self):
        return False

    def reiniciar(self):
        pass
