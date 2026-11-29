# Vida do jogador (encapsulada).
# Dono: Pedro


class Vida:
    def __init__(self, maxima):
        self._maxima = maxima
        self._atual = maxima

    @property
    def atual(self):
        return self._atual

    @property
    def maxima(self):
        return self._maxima

    @property
    def morreu(self):
        return self._atual <= 0

    @property
    def cheia(self):
        return self._atual >= self._maxima

    def receber_dano(self, quantidade):
        self._atual = max(0, self._atual - quantidade)

    def curar(self, quantidade):
        self._atual = min(self._maxima, self._atual + quantidade)

    def reiniciar(self):
        self._atual = self._maxima