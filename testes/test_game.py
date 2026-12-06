"""Testes das regras de encerramento da partida."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from game import decide_winner


class JogadorFalso:
    """Representa um jogador apenas com seu contador de moedas."""
    def __init__(self, moedas):
        self.contadores = {'moeda': moedas}


class TestDecideWinner(unittest.TestCase):

    def test_partida_ainda_nao_terminou(self):
        jogadores = [JogadorFalso(5), JogadorFalso(3)]

        resultado = decide_winner(jogadores, 30)

        self.assertIsNone(resultado)

    def test_jogador_1_vence_por_ter_mais_moedas(self):
        jogadores = [JogadorFalso(8), JogadorFalso(4)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (1, 'tempo'))

    def test_jogador_2_vence_por_ter_mais_moedas(self):
        jogadores = [JogadorFalso(2), JogadorFalso(7)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (2, 'tempo'))

    def test_empate_quando_jogadores_tem_mesma_quantidade_de_moedas(self):
        jogadores = [JogadorFalso(5), JogadorFalso(5)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (0, 'tempo'))


if __name__ == '__main__':
    unittest.main()