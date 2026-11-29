# classes/gerador_itens.py
# Dono: Ryan
# Surgimento de armas e coletáveis no mapa, e coleta pelos jogadores (GDD 10).
#
# Uso pelo Jogo (Davi), uma vez por quadro:
#     gerador.update(dt, jogadores)
#     coletas, conflitos = gerador.coletar(jogadores, querem_arma)
#     gerador.draw(tela)
# - `jogadores`: objetos com `.pos` (Vector2) e `.velocidade` (px/s).
# - `querem_arma`: jogadores que deram um toque no botão de ação sem arma
#   (decidido pelo botão do Tiago). Coletáveis são pegos só por encostar.
# - `coletas`: lista de Coleta(jogador, item) para aplicar o efeito
#   (curar, bônus, pegar arma) e registrar no ContadorColetaveis.
# - `conflitos`: lista de (item, [jogadores]) pegos no mesmo quadro: o item
#   some e cada jogador deve ser atordoado por ATORDOAMENTO_PEGADA_SIMULTANEA.
# Na morte súbita, desligar corações com `gerador.permitir_coracoes = False`.
import random
from collections import namedtuple

import pygame

from configuracao import (
    TIPOS_ARMA, PESOS_ITENS, TEMPO_APARICAO_ARMA,
    ARMAS_PRIMEIRA_LEVA_TEMPO, ARMAS_PRIMEIRA_LEVA_QUANTIDADE,
    ARMAS_INTERVALO, ARMAS_PRIMEIRA, ARMAS_MAXIMO,
    ITENS_INTERVALO, ITENS_PRIMEIRO, ITENS_MAXIMO,
    DISTANCIA_MIN_SURGIMENTO, DIFERENCA_MAX_CHEGADA,
)
from classes.item_no_chao import ItemNoChao

Coleta = namedtuple("Coleta", ["jogador", "item"])

_TIPOS_CORACAO = ("coracao_vermelho", "coracao_verde")
_TOLERANCIA_PONTO = 0.5   # px para considerar dois pontos iguais


class GeradorItens:
    def __init__(self, mapa, aleatorio=None):
        self.mapa = mapa
        self.aleatorio = aleatorio or random.Random()
        self.reiniciar()

    def reiniciar(self):
        """Estado do começo de rodada: sem itens e relógio zerado."""
        self.itens = []
        self.tempo = 0.0
        self.primeira_leva_feita = False
        self.proxima_arma = ARMAS_PRIMEIRA
        self.proximo_item = ITENS_PRIMEIRO
        self.permitir_coracoes = True

    # ------------------------------------------------------------------ consultas
    @property
    def armas(self):
        return [i for i in self.itens if i.eh_arma]

    @property
    def coletaveis(self):
        return [i for i in self.itens if not i.eh_arma]

    def _ponto_livre(self, ponto):
        return all(i.pos.distance_to(ponto) > _TOLERANCIA_PONTO for i in self.itens)

    @staticmethod
    def _passa_filtro(ponto, jogadores):
        """Longe dos dois jogadores e com tempos de chegada parecidos (GDD 10)."""
        tempos = []
        for jogador in jogadores:
            distancia = ponto.distance_to(jogador.pos)
            if distancia < DISTANCIA_MIN_SURGIMENTO:
                return False
            tempos.append(distancia / max(jogador.velocidade, 1e-6))
        return len(tempos) < 2 or max(tempos) - min(tempos) <= DIFERENCA_MAX_CHEGADA

    @staticmethod
    def _diferenca_chegada(ponto, jogadores):
        tempos = [ponto.distance_to(j.pos) / max(j.velocidade, 1e-6) for j in jogadores]
        return max(tempos) - min(tempos) if len(tempos) >= 2 else 0.0

    def pontos_validos(self, jogadores):
        """Pontos livres que passam no filtro de distância e de tempo de chegada."""
        return [p for p in self.mapa.pontos_surgimento
                if self._ponto_livre(p) and self._passa_filtro(p, jogadores)]

    def _escolher_ponto(self, jogadores):
        """Sorteia um ponto válido. Se nenhum passar no filtro, usa o ponto livre
        mais justo (menor diferença de chegada), de preferência a 200 px dos
        jogadores [P]. None se não houver ponto livre."""
        validos = self.pontos_validos(jogadores)
        if validos:
            return self.aleatorio.choice(validos)
        livres = [p for p in self.mapa.pontos_surgimento if self._ponto_livre(p)]
        if not livres:
            return None
        longe = [p for p in livres
                 if all(p.distance_to(j.pos) >= DISTANCIA_MIN_SURGIMENTO for j in jogadores)]
        if longe:
            livres = longe
        return min(livres, key=lambda p: self._diferenca_chegada(p, jogadores))

    def _pares_espelhados(self):
        """Pares (p, espelho em x) livres, com p na metade esquerda."""
        meio = self.mapa.largura / 2
        pares = []
        for p in self.mapa.pontos_surgimento:
            if p.x >= meio or not self._ponto_livre(p):
                continue
            espelho = pygame.Vector2(self.mapa.largura - p.x, p.y)
            for q in self.mapa.pontos_surgimento:
                if q.distance_to(espelho) <= _TOLERANCIA_PONTO and self._ponto_livre(q):
                    pares.append((p, q))
                    break
        return pares

    # ------------------------------------------------------------------ surgimento
    @staticmethod
    def _par_passa_filtro(par, jogadores):
        """Filtro para um par espelhado: as duas armas a pelo menos 200 px de cada
        jogador, e o tempo de cada um até a arma mais próxima dele parecido."""
        tempos = []
        for jogador in jogadores:
            distancias = [p.distance_to(jogador.pos) for p in par]
            if min(distancias) < DISTANCIA_MIN_SURGIMENTO:
                return False
            tempos.append(min(distancias) / max(jogador.velocidade, 1e-6))
        return len(tempos) < 2 or max(tempos) - min(tempos) <= DIFERENCA_MAX_CHEGADA

    def _primeira_leva(self, jogadores):
        """Aos 8 s: 4 armas, em dois pares espelhados do mesmo tipo."""
        pares = self._pares_espelhados()
        necessarios = ARMAS_PRIMEIRA_LEVA_QUANTIDADE // 2
        bons = [par for par in pares if self._par_passa_filtro(par, jogadores)]
        if len(bons) < necessarios:
            # Sem pares justos suficientes: completa com pares que ao menos
            # respeitam a distância de 200 px [P]; em último caso, qualquer par livre.
            longe = [par for par in pares
                     if all(p.distance_to(j.pos) >= DISTANCIA_MIN_SURGIMENTO
                            for p in par for j in jogadores)]
            bons = longe if len(longe) >= necessarios else pares
        candidatos = bons
        quantidade_pares = min(ARMAS_PRIMEIRA_LEVA_QUANTIDADE // 2, len(candidatos))
        for p, q in self.aleatorio.sample(candidatos, quantidade_pares):
            tipo = self.aleatorio.choice(TIPOS_ARMA)
            self.itens.append(ItemNoChao(tipo, p, TEMPO_APARICAO_ARMA))
            self.itens.append(ItemNoChao(tipo, q, TEMPO_APARICAO_ARMA))
        self.primeira_leva_feita = True

    def _surgir_arma(self, jogadores):
        ponto = self._escolher_ponto(jogadores)
        if ponto is not None:
            tipo = self.aleatorio.choice(TIPOS_ARMA)
            self.itens.append(ItemNoChao(tipo, ponto, TEMPO_APARICAO_ARMA))

    def _sortear_tipo_coletavel(self):
        pesos = {t: p for t, p in PESOS_ITENS.items()
                 if self.permitir_coracoes or t not in _TIPOS_CORACAO}
        tipos = list(pesos)
        return self.aleatorio.choices(tipos, weights=[pesos[t] for t in tipos])[0]

    def _surgir_coletavel(self, jogadores):
        ponto = self._escolher_ponto(jogadores)
        if ponto is not None:
            self.itens.append(ItemNoChao(self._sortear_tipo_coletavel(), ponto))

    def update(self, dt, jogadores):
        """Avança o relógio da rodada, remove itens expirados e faz surgir novos."""
        self.tempo += dt
        for item in self.itens:
            item.update(dt)
        self.itens = [i for i in self.itens if not i.expirou]

        if not self.primeira_leva_feita and self.tempo >= ARMAS_PRIMEIRA_LEVA_TEMPO:
            self._primeira_leva(jogadores)

        while self.tempo >= self.proxima_arma:
            if len(self.armas) < ARMAS_MAXIMO:
                self._surgir_arma(jogadores)
            self.proxima_arma += ARMAS_INTERVALO

        while self.tempo >= self.proximo_item:
            if len(self.coletaveis) < ITENS_MAXIMO:
                self._surgir_coletavel(jogadores)
            self.proximo_item += ITENS_INTERVALO

    # ------------------------------------------------------------------ coleta
    def coletar(self, jogadores, querem_arma=()):
        """Resolve as pegadas deste quadro e remove os itens pegos.

        Coletáveis: pegos ao encostar (até RAIO_COLETA do centro).
        Armas: só por quem está em `querem_arma`; cada um pega a mais próxima.
        Se dois jogadores pegam o mesmo item no mesmo quadro, ele some e vira conflito.
        """
        pegadores = {}   # id(item) -> (item, [jogadores])

        for jogador in jogadores:
            for item in self.coletaveis:
                if item.pode_ser_pego and item.alcancavel(jogador.pos):
                    pegadores.setdefault(id(item), (item, []))[1].append(jogador)

            if any(jogador is j for j in querem_arma):
                ao_alcance = [a for a in self.armas if a.pode_ser_pego and a.alcancavel(jogador.pos)]
                if ao_alcance:
                    arma = min(ao_alcance, key=lambda a: a.pos.distance_squared_to(jogador.pos))
                    pegadores.setdefault(id(arma), (arma, []))[1].append(jogador)

        coletas, conflitos = [], []
        for item, quem in pegadores.values():
            if len(quem) == 1:
                coletas.append(Coleta(quem[0], item))
            else:
                conflitos.append((item, quem))

        pegos = {id(item) for item, _ in pegadores.values()}
        self.itens = [i for i in self.itens if id(i) not in pegos]
        return coletas, conflitos

    def draw(self, tela):
        for item in self.itens:
            item.draw(tela)
