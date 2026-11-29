# Testes da matriz de defesa.
# Dono: Pedro

from classes.temporizador import Temporizador
from classes.vida import Vida


def teste_temporizador():
    t = Temporizador(1.0)
    assert not t.terminou
    t.update(0.5)
    assert t.restante == 0.5
    assert not t.terminou
    t.update(0.5)
    assert t.terminou
    t.update(0.5)
    assert t.restante == 0
    t.reiniciar()
    assert t.restante == 1.0 and not t.terminou


def teste_vida():
    v = Vida(100)
    v.receber_dano(30)
    assert v.atual == 70 and not v.morreu
    v.curar(50)
    assert v.atual == 100 and v.cheia
    v.receber_dano(500)
    assert v.atual == 0 and v.morreu
    v.reiniciar()
    assert v.atual == 100


if __name__ == "__main__":
    teste_temporizador()
    teste_vida()
    print("Tudo certo!")