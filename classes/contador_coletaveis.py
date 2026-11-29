# classes/contador_coletaveis.py
# Dono: Ryan
# Quantidade coletada de cada tipo, um contador por jogador.
#
# Encapsulado: só os métodos alteram os contadores. A interface (Davi) lê
# com quantidade(tipo) ou como_dicionario() para mostrar no HUD.


class ContadorColetaveis:
    def __init__(self):
        self._quantidades = {}   # tipo -> quantidade coletada

    def registrar(self, tipo):
        """Soma 1 a quantidade coletada do tipo."""
        if not isinstance(tipo, str) or not tipo:
            raise ValueError(f"tipo de coletável inválido: {tipo!r}")
        self._quantidades[tipo] = self._quantidades.get(tipo, 0) + 1

    def quantidade(self, tipo):
        """Devolve a quantidade coletada do tipo."""
        return self._quantidades.get(tipo, 0)

    def total(self):
        """Total coletado, somando todos os tipos."""
        return sum(self._quantidades.values())

    def como_dicionario(self):
        """Cópia de {tipo: quantidade}, para exibir sem permitir alteração."""
        return dict(self._quantidades)

    def zerar(self):
        self._quantidades.clear()
