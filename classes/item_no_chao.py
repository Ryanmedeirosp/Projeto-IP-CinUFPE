# classes/item_no_chao.py
# Dono: Ryan
# Armas e itens no mapa.
#
# Um ItemNoChao é uma arma (espada, escudo, arco) ou um coletável
# (coração vermelho, coração verde, bônus de velocidade, poção) parado no chão.
# Ele cuida só da própria vida: aparição, piscada, conversão do coração e
# se pode ser pego. O efeito ao ser pego é aplicado por quem o coleta.
#
# Obs.: o tempo é contado aqui com um float porque o Temporizador (Pedro)
# ainda não está implementado. Trocar por Temporizador quando estiver pronto.
import pygame

from configuracao import (
    TIPOS_ARMA, TIPOS_COLETAVEL, RAIO_COLETA,
    ARMA_VIDA_NO_CHAO, ARMA_PISCA, ITEM_VIDA, ITEM_PISCA, ITEM_CONVERSAO,
    INTERVALO_PISCADA_ITEM, CURA_CORACAO_VERMELHO, CURA_CORACAO_VERDE,
    CORES_ITENS, TAMANHOS_ITENS,
)


class ItemNoChao:
    def __init__(self, tipo, pos, tempo_aparicao=0.0):
        if tipo not in TIPOS_ARMA and tipo not in TIPOS_COLETAVEL:
            raise ValueError(f"tipo de item desconhecido: {tipo!r}")

        self.tipo = tipo
        self.pos = pygame.Vector2(pos)
        self.eh_arma = tipo in TIPOS_ARMA

        self.vida_total = ARMA_VIDA_NO_CHAO if self.eh_arma else ITEM_VIDA
        self.tempo_piscada = ARMA_PISCA if self.eh_arma else ITEM_PISCA
        self.restante = self.vida_total            # s até sumir (conta desde o surgimento)
        self.tempo_aparicao = tempo_aparicao        # duração da animação de aparição
        self.aparicao_restante = tempo_aparicao     # s até poder ser pego

    def update(self, dt):
        """Avança o tempo de vida, a aparição e a conversão do coração."""
        self.aparicao_restante = max(0.0, self.aparicao_restante - dt)
        self.restante = max(0.0, self.restante - dt)

        # Coração vermelho vira verde com 1,5 s restantes, sem tempo extra.
        if self.tipo == "coracao_vermelho" and self.restante <= ITEM_CONVERSAO:
            self.tipo = "coracao_verde"

    @property
    def expirou(self):
        return self.restante <= 0

    @property
    def pode_ser_pego(self):
        return self.aparicao_restante <= 0 and not self.expirou

    @property
    def piscando(self):
        return 0 < self.restante <= self.tempo_piscada

    @property
    def visivel(self):
        """False nos quadros "apagados" da piscada."""
        if not self.piscando:
            return True
        tempo_piscando = self.tempo_piscada - self.restante
        return int(tempo_piscando / INTERVALO_PISCADA_ITEM) % 2 == 0

    @property
    def cura(self):
        """PV que o item cura (0 se não for coração)."""
        if self.tipo == "coracao_vermelho":
            return CURA_CORACAO_VERMELHO
        if self.tipo == "coracao_verde":
            return CURA_CORACAO_VERDE
        return 0

    def alcancavel(self, pos):
        """True se `pos` (centro do jogador) está a até RAIO_COLETA do centro do item."""
        return self.pos.distance_squared_to(pos) <= RAIO_COLETA * RAIO_COLETA

    def draw(self, tela):
        if self.expirou or not self.visivel:
            return

        raio = TAMANHOS_ITENS[self.tipo]
        if self.aparicao_restante > 0 and self.tempo_aparicao > 0:
            # Animação de aparição: cresce de 20% a 100% do tamanho.
            progresso = 1 - self.aparicao_restante / self.tempo_aparicao
            raio = max(2, round(raio * (0.2 + 0.8 * progresso)))

        cor = CORES_ITENS[self.tipo]
        x, y = round(self.pos.x), round(self.pos.y)

        if self.tipo == "espada":
            pygame.draw.line(tela, cor, (x - raio, y + raio), (x + raio, y - raio), 4)
        elif self.tipo == "escudo":
            pygame.draw.circle(tela, cor, (x, y), raio)
            pygame.draw.circle(tela, (0, 0, 0), (x, y), raio, 2)
        elif self.tipo == "arco":
            caixa = pygame.Rect(x - raio, y - raio, 2 * raio, 2 * raio)
            pygame.draw.arc(tela, cor, caixa, -1.3, 1.3, 3)
            pygame.draw.line(tela, (230, 230, 230), (x + raio // 4, y - raio), (x + raio // 4, y + raio), 1)
        elif self.tipo == "velocidade":
            pontos = [(x, y - raio), (x + raio, y), (x, y + raio), (x - raio, y)]
            pygame.draw.polygon(tela, cor, pontos)
        else:
            # Corações e poção: círculo (o coração verde é maior).
            pygame.draw.circle(tela, cor, (x, y), raio)
            pygame.draw.circle(tela, (0, 0, 0), (x, y), raio, 1)
