"""Testes de aceite da arena e do carregamento de sprites.
Dono: Ryan

Rodar a partir da raiz do projeto:
    python -m unittest discover -s testes
"""
import os
import random
import sys
import tempfile
import unittest
from collections import deque
from pathlib import Path

os.environ.setdefault('SDL_VIDEODRIVER', 'dummy')
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

import pygame
from settings import ARENA
from arena import Arena, MATRIZ_MAPA
import graphics


class Objeto:
    """Substituto mínimo de jogador/item: só precisa de .retangulo."""
    def __init__(self, centro):
        self.retangulo = pygame.Rect(0, 0, 24, 24)
        self.retangulo.center = centro


class TestArena(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        pygame.display.init()
        pygame.display.set_mode((1, 1))

    @classmethod
    def tearDownClass(cls):
        pygame.quit()

    def test_matriz_15x25_conectada_com_215_chao_e_160_paredes(self):
        self.assertEqual(len(MATRIZ_MAPA), 15)
        self.assertTrue(all(len(linha) == 25 and set(linha) <= {'#', '.'} for linha in MATRIZ_MAPA))
        chao = {(x, y) for y, linha in enumerate(MATRIZ_MAPA) for x, c in enumerate(linha) if c == '.'}
        self.assertEqual(len(chao), 215)
        self.assertEqual(sum(linha.count('#') for linha in MATRIZ_MAPA), 160)
        # busca em largura: todo chão precisa ser alcançável a partir de um tile qualquer
        inicio = next(iter(chao))
        vistos, fila = {inicio}, deque([inicio])
        while fila:
            x, y = fila.popleft()
            for vizinho in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if vizinho in chao and vizinho not in vistos:
                    vistos.add(vizinho)
                    fila.append(vizinho)
        self.assertEqual(vistos, chao)

    def test_png_com_dimensao_errada_gera_value_error(self):
        with tempfile.TemporaryDirectory() as pasta:
            caminho = os.path.join(pasta, 'errada.png')
            pygame.image.save(pygame.Surface((100, 100)), caminho)
            with self.assertRaises(ValueError):
                Arena(caminho)

    def test_png_oficial_tem_o_tamanho_da_matriz(self):
        self.assertEqual(Arena().imagem.get_size(), (ARENA.colunas * ARENA.tamanho_celula, ARENA.linhas * ARENA.tamanho_celula))

    def test_clear_line(self):
        arena = Arena()
        # Linha 7: chão de x=1 até x=7 e parede em x=8.
        self.assertTrue(arena.clear_line(arena.tile_center(1, 7), arena.tile_center(7, 7)))
        self.assertFalse(arena.clear_line(arena.tile_center(1, 7), arena.tile_center(12, 7)))

    def test_free_position_em_chao_e_longe_dos_ocupados(self):
        arena = Arena()
        random.seed(7)
        jogadores = [Objeto(posicao) for posicao in arena.posicoes_iniciais]
        itens = []
        for _ in range(30):
            posicao = arena.free_position(jogadores, itens)
            self.assertIsNotNone(posicao)
            self.assertIn(posicao, arena.chao)
            for outro in jogadores + itens:
                self.assertGreaterEqual(pygame.Vector2(posicao).distance_to(outro.retangulo.center), 31)
            itens.append(Objeto(posicao))

    def test_posicoes_iniciais_estao_no_chao(self):
        arena = Arena()
        for posicao in arena.posicoes_iniciais:
            self.assertIn(posicao, arena.chao)

    def test_load_sprite_usa_cache(self):
        relativo = 'maps/arena.png'
        self.assertIs(graphics.load_sprite(relativo), graphics.load_sprite(relativo))


if __name__ == '__main__':
    unittest.main()
