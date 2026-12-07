"""Testes das regras de encerramento da partida."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from game import decide_winner, Game


class JogadorFalso:
    """Representa um jogador apenas com seu contador de moedas."""
    def __init__(self, moedas):
        self.contadores = {'moeda': moedas}


class JogadorComVida:
    """Representa um jogador com vida e contador de moedas."""

    def __init__(self, vida, moedas):
        self.vida = vida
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

    def test_jogador_1_vence_por_tempo_mesmo_com_ambos_vivos(self):
        jogadores = [JogadorFalso(moedas=8), JogadorFalso(moedas=3)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (1, 'tempo'))


class TestEncerrarPorEliminacao(unittest.TestCase):

    def test_jogador_1_vence_quando_jogador_2_e_eliminado(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=5, moedas=3), JogadorComVida(vida=0, moedas=8)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (1, 'eliminação'))

    def test_jogador_2_vence_quando_jogador_1_e_eliminado(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=0, moedas=8), JogadorComVida(vida=5, moedas=3)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (2, 'eliminação'))

    def test_jogador_1_vence_quando_ambos_sao_eliminados_e_tem_mais_moedas(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=0, moedas=8), JogadorComVida(vida=0, moedas=3)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (1, 'eliminação'))

    def test_jogador_2_vence_quando_ambos_sao_eliminados_e_tem_mais_moedas(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=0, moedas=2), JogadorComVida(vida=0, moedas=7)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (2, 'eliminação'))

    def test_empate_quando_ambos_sao_eliminados_e_tem_mesmas_moedas(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=0, moedas=5), JogadorComVida(vida=0, moedas=5)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (0, 'eliminação'))

    def test_partida_nao_termina_enquanto_ambos_estao_vivos(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=5, moedas=3), JogadorComVida(vida=4, moedas=8)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertIsNone(jogo.resultado)


    def test_update_encerra_partida_quando_ataque_elimina_jogador(self):
        class JogadorTeste:
            def __init__(self, vida, tecla_ataque):
                self.vida = vida
                self.contadores = {'moeda': 0}
                self.controles = type('Controles', (), {'ataque': tecla_ataque})()

            def update(self, delta_tempo, teclas, arena):
                pass

            def receber_dano(self):
                self.vida = max(0, self.vida - 1)


        class ItensFalsos:
            def update(self, delta_tempo):
                return []


        class CombateFalso:
            def atacar(self, atacante, alvo, arena):
                return ('espada', True)

            def update(self, delta_tempo, arena, jogadores):
                return []

        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorTeste(vida=5, tecla_ataque='F'), JogadorTeste(vida=1, tecla_ataque='ENTER')]
        jogo.itens = ItensFalsos()
        jogo.combate = CombateFalso()
        jogo.arena = None
        jogo.audio = None
        jogo.tempo_restante = 30
        jogo.morte_subita = False
        jogo.resultado = None

        jogo.update(0.016, None, 0.016, {'F'})

        self.assertEqual(jogo.jogadores[1].vida, 0)
        self.assertEqual(jogo.resultado, (1, 'eliminação'))


if __name__ == '__main__':
    unittest.main()
