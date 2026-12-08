"""Testes das regras de encerramento da partida."""
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from game import decide_winner, Game
from main import App


class JogadorFalso:
    """Representa um jogador com vida e contador de moedas."""

    def __init__(self, vida, moedas):
        self.vida = vida
        self.contadores = {'moeda': moedas}


class JogadorComVida:
    """Representa um jogador com vida e contador de moedas."""

    def __init__(self, vida, moedas):
        self.vida = vida
        self.contadores = {'moeda': moedas}


class JogadorTeste(JogadorComVida):
    """Representa um jogador para testar o método update de Game."""

    def __init__(self, vida, moedas, tecla_ataque):
        super().__init__(vida, moedas)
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


class AplicacaoTeste(App):
    """Representa uma aplicação simplificada para testar a integração."""

    def __init__(self):
        self.estado = 'jogo'
        self.apertadas = set()
        self.jogo = None
        self.resultado_encaminhado = False
        self.morte_subita_iniciada = False

    def _terminar_partida(self):
        self.resultado_encaminhado = True

    def _modo_morte_subita(self):
        self.morte_subita_iniciada = True


class TestDecideWinner(unittest.TestCase):

    def test_partida_ainda_nao_terminou(self):
        jogadores = [JogadorFalso(5, 5), JogadorFalso(3, 3)]

        resultado = decide_winner(jogadores, 30)

        self.assertIsNone(resultado)

    def test_jogador_1_vence_por_ter_mais_vida(self):
        jogadores = [JogadorFalso(5, 2), JogadorFalso(3, 8)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (1, 'tempo'))

    def test_jogador_2_vence_por_ter_mais_vida(self):
        jogadores = [JogadorFalso(2, 8), JogadorFalso(5, 3)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (2, 'tempo'))

    def test_jogador_1_vence_por_ter_mais_moedas_com_vidas_iguais(self):
        jogadores = [JogadorFalso(4, 8), JogadorFalso(4, 3)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (1, 'tempo'))

    def test_jogador_2_vence_por_ter_mais_moedas_com_vidas_iguais(self):
        jogadores = [JogadorFalso(4, 2), JogadorFalso(4, 7)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (2, 'tempo'))

    def test_empate_em_vida_e_moedas_solicita_morte_subita(self):
        jogadores = [JogadorFalso(3, 5), JogadorFalso(3, 5)]

        resultado = decide_winner(jogadores, 0)

        self.assertEqual(resultado, (0, 'tempo'))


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
        jogo.morte_subita = False
        jogo.jogadores = [JogadorComVida(vida=0, moedas=8), JogadorComVida(vida=0, moedas=3)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (1, 'eliminação'))

    def test_jogador_2_vence_quando_ambos_sao_eliminados_e_tem_mais_moedas(self):
        jogo = Game.__new__(Game)
        jogo.morte_subita = False
        jogo.jogadores = [JogadorComVida(vida=0, moedas=2), JogadorComVida(vida=0, moedas=7)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (2, 'eliminação'))

    def test_empate_quando_ambos_sao_eliminados_e_tem_mesmas_moedas(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=0, moedas=5), JogadorComVida(vida=0, moedas=5)]
        jogo.resultado = None
        jogo.morte_subita = False

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (0, 'eliminação'))

    def test_empate_na_morte_subita_quando_ambos_sao_eliminados(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=0, moedas=8), JogadorComVida(vida=0, moedas=3)]
        jogo.resultado = None
        jogo.morte_subita = True

        jogo.encerrar_por_eliminacao()

        self.assertEqual(jogo.resultado, (0, 'eliminação'))

    def test_partida_nao_termina_enquanto_ambos_estao_vivos(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorComVida(vida=5, moedas=3), JogadorComVida(vida=4, moedas=8)]
        jogo.resultado = None

        jogo.encerrar_por_eliminacao()

        self.assertIsNone(jogo.resultado)

    def test_update_nao_reduz_tempo_na_morte_subita(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorTeste(1, 3, 'F'), JogadorTeste(1, 5, 'ENTER')]
        jogo.itens = ItensFalsos()
        jogo.combate = CombateFalso()
        jogo.arena = None
        jogo.audio = None
        jogo.tempo_restante = 30
        jogo.morte_subita = True
        jogo.resultado = None

        jogo.update(1, None, 1)

        self.assertEqual(jogo.tempo_restante, 30)

    def test_update_jogador_vence_morte_subita_ao_eliminar_adversario(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorTeste(1, 0, 'F'), JogadorTeste(1, 0, 'ENTER')]
        jogo.itens = ItensFalsos()
        jogo.combate = CombateFalso()
        jogo.arena = None
        jogo.audio = None
        jogo.tempo_restante = 30
        jogo.morte_subita = True
        jogo.resultado = None

        jogo.update(0.016, None, 0.016, {'F'})

        self.assertEqual(jogo.jogadores[1].vida, 0)
        self.assertEqual(jogo.resultado, (1, 'eliminação'))

    def test_update_encerra_partida_quando_ataque_elimina_jogador(self):
        jogo = Game.__new__(Game)
        jogo.jogadores = [JogadorTeste(5, 0, 'F'), JogadorTeste(1, 0, 'ENTER')]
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

    def test_iniciar_morte_subita_reinicia_estado_dos_jogadores(self):
        class JogadorFalso:
            def __init__(self):
                self.vida = 0
                self.recarga = 5.0
                self.tempo_efeito_dano = 0.18
                self.posicao = None
                self.sincronizado = False

            def sincronizar_retangulo(self):
                self.sincronizado = True

        class ArenaFalsa:
            posicoes_iniciais = [(10, 20), (30, 40)]

        class CombateFalso:
            def __init__(self):
                self.projeteis = [1, 2]
                self.golpes = [1, 2]

        jogo = Game.__new__(Game)
        jogo.arena = ArenaFalsa()
        jogo.jogadores = [JogadorFalso(), JogadorFalso()]
        jogo.combate = CombateFalso()
        jogo.morte_subita = False
        jogo.resultado = (0, 'tempo')
        jogo.tempo_parado = 0

        jogo.iniciar_morte_subita()

        self.assertTrue(jogo.morte_subita)
        self.assertIsNone(jogo.resultado)
        self.assertEqual(jogo.tempo_parado, 2.0)

        for jogador in jogo.jogadores:
            self.assertEqual(jogador.vida, 1)
            self.assertEqual(jogador.recarga, 0.0)
            self.assertEqual(jogador.tempo_efeito_dano, 0.0)
            self.assertTrue(jogador.sincronizado)

        self.assertEqual(tuple(jogo.jogadores[0].posicao), (10, 20))
        self.assertEqual(tuple(jogo.jogadores[1].posicao), (30, 40))
        self.assertEqual(jogo.combate.projeteis, [])
        self.assertEqual(jogo.combate.golpes, [])


class TestIntegracaoMorteSubita(unittest.TestCase):

    def test_vitoria_na_morte_subita_encaminha_para_resultado(self):
        class JogoFalso:
            resultado = (1, 'eliminação')

            def update(self, delta_tempo, teclas, elapsed, apertadas):
                pass

        app = AplicacaoTeste()
        app.jogo = JogoFalso()

        import pygame
        get_pressed_original = pygame.key.get_pressed
        pygame.key.get_pressed = lambda: None

        try:
            app._atualizar(0.016, 0.016)
        finally:
            pygame.key.get_pressed = get_pressed_original

        self.assertTrue(app.resultado_encaminhado)
        self.assertFalse(app.morte_subita_iniciada)

    def test_empate_por_tempo_inicia_morte_subita(self):
        class JogoFalso:
            resultado = (0, 'tempo')

            def update(self, delta_tempo, teclas, elapsed, apertadas):
                pass

        app = AplicacaoTeste()
        app.jogo = JogoFalso()

        import pygame
        get_pressed_original = pygame.key.get_pressed
        pygame.key.get_pressed = lambda: None

        try:
            app._atualizar(0.016, 0.016)
        finally:
            pygame.key.get_pressed = get_pressed_original

        self.assertTrue(app.morte_subita_iniciada)
        self.assertFalse(app.resultado_encaminhado)

    def test_empate_por_eliminacao_encaminha_para_resultado(self):
        class JogoFalso:
            resultado = (0, 'eliminação')

            def update(self, delta_tempo, teclas, elapsed, apertadas):
                pass

        app = AplicacaoTeste()
        app.jogo = JogoFalso()

        import pygame
        get_pressed_original = pygame.key.get_pressed
        pygame.key.get_pressed = lambda: None

        try:
            app._atualizar(0.016, 0.016)
        finally:
            pygame.key.get_pressed = get_pressed_original

        self.assertTrue(app.resultado_encaminhado)
        self.assertFalse(app.morte_subita_iniciada)


if __name__ == '__main__':
    unittest.main()
