# Testes do mapa e de validar_mapa.
# Dono: Ryan
#
# Como rodar, a partir da raiz do projeto:
#     python testes/test_mapa.py
# (também funciona com pytest, se estiver instalado). Não abre janela.
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import pygame

from configuracao import (
    RAIO_COLETA, ITEM_VIDA, ITEM_CONVERSAO, ARMA_VIDA_NO_CHAO, TEMPO_APARICAO_ARMA,
    ARMAS_PRIMEIRA, ARMAS_INTERVALO, ARMAS_MAXIMO, ITENS_MAXIMO, ITENS_PRIMEIRO,
    BONUS_VELOCIDADE_DURACAO, POCAO_MULT, DISTANCIA_MIN_SURGIMENTO,
    CURA_CORACAO_VERMELHO, CURA_CORACAO_VERDE,
)
from utils import colisao
from classes.mapa import Mapa, criar_mapa_1, validar_mapa
from classes.item_no_chao import ItemNoChao
from classes.bonus import Bonus, adicionar_bonus, atualizar_bonus, multiplicador_total
from classes.contador_coletaveis import ContadorColetaveis
from classes.gerador_itens import GeradorItens


class JogadorFalso:
    """Só o que o gerador precisa: posição e velocidade."""
    def __init__(self, pos, velocidade=220):
        self.pos = pygame.Vector2(pos)
        self.velocidade = velocidade


def avancar(objeto, segundos, *args, passo=1 / 60):
    for _ in range(round(segundos / passo)):
        objeto.update(passo, *args)


# --------------------------------------------------------------------- colisão
def test_circulo_retangulo():
    rect = pygame.Rect(100, 100, 50, 50)
    assert colisao.circulo_retangulo((90, 125), 18, rect)        # invade pela esquerda
    assert not colisao.circulo_retangulo((80, 125), 18, rect)    # longe
    assert not colisao.circulo_retangulo((82, 125), 18, rect)    # só encosta
    assert colisao.circulo_retangulo((125, 125), 18, rect)       # centro dentro


def test_empurrar_para_fora():
    rect = pygame.Rect(100, 100, 50, 50)
    novo = colisao.empurrar_para_fora((90, 125), 18, rect)
    assert not colisao.circulo_retangulo(novo, 18, rect)
    assert abs(novo.x - 82) < 1e-6 and abs(novo.y - 125) < 1e-6
    novo = colisao.empurrar_para_fora((105, 125), 18, rect)      # centro dentro, perto da esquerda
    assert novo.x < 100 and not colisao.circulo_retangulo(novo, 18, rect)


def test_circulos_e_separacao_suave():
    assert colisao.circulo_circulo((0, 0), 18, (30, 0), 18)
    assert not colisao.circulo_circulo((0, 0), 18, (36, 0), 18)
    d1, d2 = colisao.separar_circulos((0, 0), 18, (30, 0), 18, fator=1.0)
    assert abs(d1.x + 3) < 1e-6 and abs(d2.x - 3) < 1e-6        # cada um anda metade
    d1, d2 = colisao.separar_circulos((10, 10), 18, (10, 10), 18)  # centros iguais: sem erro
    assert d1.length() > 0 and d1 == -d2


def test_linha_livre():
    obstaculos = [pygame.Rect(480, 260, 64, 120)]
    assert not colisao.linha_livre((100, 320), (924, 320), obstaculos)
    assert colisao.linha_livre((100, 100), (924, 100), obstaculos)


def test_manter_na_arena():
    assert colisao.manter_na_arena((-5, 700), 18, 1024, 640) == pygame.Vector2(18, 622)


# --------------------------------------------------------------------- mapa
def test_mapa_1_dados_do_gdd():
    mapa = criar_mapa_1()
    assert len(mapa.obstaculos) == 5
    assert len(mapa.pontos_surgimento) == 14
    assert mapa.inicios == [pygame.Vector2(100, 320), pygame.Vector2(924, 320)]
    assert Mapa().obstaculos == mapa.obstaculos                 # Mapa() continua valendo


def test_mapa_1_valido():
    assert validar_mapa(criar_mapa_1()) == []


def test_mapa_2_sugerido_valido():
    mapa_2 = Mapa(
        obstaculos=[(320, 150, 384, 48), (320, 442, 384, 48), (480, 300, 64, 40)],
        pontos_surgimento=[(120, 320), (160, 120), (160, 520), (260, 320), (400, 320),
                           (904, 320), (864, 120), (864, 520), (764, 320), (624, 320),
                           (512, 80), (512, 560)],
        nome="Mapa 2",
    )
    assert validar_mapa(mapa_2) == []


def test_validar_mapa_acusa_erros():
    sem_simetria = Mapa(obstaculos=[(480, 260, 64, 120), (240, 120, 64, 120)])
    assert any("espelho" in e for e in validar_mapa(sem_simetria))
    perto_da_parede = Mapa(obstaculos=[(50, 260, 64, 120), (910, 260, 64, 120)])
    assert any("parede" in e for e in validar_mapa(perto_da_parede))
    ponto_colado = Mapa(pontos_surgimento=[(512, 240), (512, 400)])
    assert any("obstáculo" in e for e in validar_mapa(ponto_colado))


def test_mapa_linha_livre_e_resolver_colisao():
    mapa = criar_mapa_1()
    assert not mapa.linha_livre((100, 320), (924, 320))         # pilar central no meio
    corrigido = mapa.resolver_colisao((470, 320), 18)
    assert not mapa.colide(corrigido, 18)
    assert mapa.colide((5, 320), 8)                              # flecha na parede


# --------------------------------------------------------------------- item no chão
def test_item_raio_de_coleta():
    item = ItemNoChao("pocao", (300, 300))
    assert item.alcancavel((300 + RAIO_COLETA, 300))
    assert not item.alcancavel((300 + RAIO_COLETA + 1, 300))


def test_item_vida_e_piscada():
    item = ItemNoChao("pocao", (300, 300))
    avancar(item, ITEM_VIDA - 2.0)
    assert item.piscando and not item.expirou
    visibilidades = set()
    for _ in range(30):
        item.update(1 / 60)
        visibilidades.add(item.visivel)
    assert visibilidades == {True, False}
    avancar(item, 2.0)
    assert item.expirou and not item.pode_ser_pego


def test_arma_aparicao_e_vida():
    arma = ItemNoChao("espada", (300, 300), TEMPO_APARICAO_ARMA)
    assert not arma.pode_ser_pego
    avancar(arma, TEMPO_APARICAO_ARMA + 0.02)
    assert arma.pode_ser_pego
    avancar(arma, ARMA_VIDA_NO_CHAO)
    assert arma.expirou


def test_coracao_vermelho_vira_verde():
    coracao = ItemNoChao("coracao_vermelho", (300, 300))
    assert coracao.cura == CURA_CORACAO_VERMELHO
    avancar(coracao, ITEM_VIDA - ITEM_CONVERSAO - 0.1)
    assert coracao.tipo == "coracao_vermelho"
    avancar(coracao, 0.2)
    assert coracao.tipo == "coracao_verde" and coracao.cura == CURA_CORACAO_VERDE
    assert coracao.restante < ITEM_CONVERSAO                    # sem tempo extra


def test_tipo_invalido():
    try:
        ItemNoChao("moeda", (0, 0))
    except ValueError:
        return
    assert False, "deveria recusar tipo desconhecido"


# --------------------------------------------------------------------- bônus
def test_bonus_multiplicadores_e_renovacao():
    ativos = {}
    adicionar_bonus(ativos, "velocidade")
    assert multiplicador_total(ativos, "velocidade") == 1.25
    assert multiplicador_total(ativos, "cadencia") == 0.75
    assert multiplicador_total(ativos, "dano") == 1.0
    atualizar_bonus(ativos, BONUS_VELOCIDADE_DURACAO - 1)
    adicionar_bonus(ativos, "velocidade")                       # não acumula, renova
    assert len(ativos) == 1 and ativos["velocidade"].restante == BONUS_VELOCIDADE_DURACAO
    adicionar_bonus(ativos, "pocao")
    assert multiplicador_total(ativos, "dano") == POCAO_MULT
    atualizar_bonus(ativos, 100)
    assert ativos == {}


def test_bonus_expirado_nao_multiplica():
    bonus = Bonus("pocao")
    bonus.update(100)
    assert not bonus.ativo and bonus.multiplicador("dano") == 1.0


# --------------------------------------------------------------------- contador
def test_contador_coletaveis():
    contador = ContadorColetaveis()
    assert contador.quantidade("pocao") == 0
    contador.registrar("pocao")
    contador.registrar("pocao")
    contador.registrar("coracao_verde")
    assert contador.quantidade("pocao") == 2
    assert contador.total() == 3
    copia = contador.como_dicionario()
    copia["pocao"] = 99                                          # não altera o original
    assert contador.quantidade("pocao") == 2


# --------------------------------------------------------------------- surgimento
def jogadores_iniciais(mapa):
    return [JogadorFalso(mapa.inicios[0], 220), JogadorFalso(mapa.inicios[1], 220)]


def test_primeira_leva_quatro_armas_espelhadas():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa, random.Random(1))
    jogadores = jogadores_iniciais(mapa)
    avancar(gerador, 7.9, jogadores)
    assert gerador.itens == []
    avancar(gerador, 0.2, jogadores)
    armas = gerador.armas
    assert len(armas) == 4
    for arma in armas:                                           # cada uma tem o par espelhado do mesmo tipo
        assert any(o is not arma and o.tipo == arma.tipo
                   and o.pos.distance_to((mapa.largura - arma.pos.x, arma.pos.y)) < 0.5
                   for o in armas)
        assert not arma.pode_ser_pego                            # ainda na animação
        for j in jogadores:                                      # longe de quem está na posição inicial
            assert arma.pos.distance_to(j.pos) >= DISTANCIA_MIN_SURGIMENTO


def test_primeira_leva_respeita_distancia_em_varias_sementes():
    mapa = criar_mapa_1()
    jogadores = jogadores_iniciais(mapa)
    for semente in range(30):
        gerador = GeradorItens(mapa, random.Random(semente))
        avancar(gerador, 8.1, jogadores)
        assert len(gerador.armas) == 4
        for arma in gerador.armas:
            for j in jogadores:
                assert arma.pos.distance_to(j.pos) >= DISTANCIA_MIN_SURGIMENTO


def test_armas_periodicas_e_maximo():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa, random.Random(2))
    jogadores = jogadores_iniciais(mapa)
    avancar(gerador, ARMAS_PRIMEIRA - 0.1, jogadores)
    assert len(gerador.armas) == 4
    avancar(gerador, 0.2, jogadores)
    assert len(gerador.armas) == 5
    avancar(gerador, ARMAS_INTERVALO * 5, jogadores)
    assert len(gerador.armas) <= ARMAS_MAXIMO


def test_coletaveis_periodicos_e_maximo():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa, random.Random(3))
    jogadores = jogadores_iniciais(mapa)
    avancar(gerador, ITENS_PRIMEIRO + 0.05, jogadores)
    assert len(gerador.coletaveis) == 1
    for _ in range(50):
        avancar(gerador, 1.0, jogadores)
        assert len(gerador.coletaveis) <= ITENS_MAXIMO


def test_filtro_de_surgimento():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa, random.Random(4))
    jogadores = jogadores_iniciais(mapa)
    for p in gerador.pontos_validos(jogadores):
        tempos = []
        for j in jogadores:
            assert p.distance_to(j.pos) >= DISTANCIA_MIN_SURGIMENTO
            tempos.append(p.distance_to(j.pos) / j.velocidade)
        assert max(tempos) - min(tempos) <= 0.4
    # O Arqueiro (mais rápido) perto de um lado elimina pontos injustos.
    rapido = [JogadorFalso((100, 320), 260), JogadorFalso((924, 320), 180)]
    assert len(gerador.pontos_validos(rapido)) < len(gerador.pontos_validos(jogadores))


def test_sem_coracoes_na_morte_subita():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa, random.Random(5))
    gerador.permitir_coracoes = False
    for _ in range(200):
        assert gerador._sortear_tipo_coletavel() not in ("coracao_vermelho", "coracao_verde")


def test_coleta_simples_e_arma_so_com_toque():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa)
    pocao = ItemNoChao("pocao", (150, 120))
    espada = ItemNoChao("espada", (150, 320))
    gerador.itens = [pocao, espada]
    j1 = JogadorFalso((150, 130))
    j2 = JogadorFalso((150, 330))
    coletas, conflitos = gerador.coletar([j1, j2], querem_arma=())
    assert conflitos == []
    assert [(c.jogador, c.item) for c in coletas] == [(j1, pocao)]
    assert gerador.itens == [espada]                             # arma não sai sem toque
    coletas, _ = gerador.coletar([j1, j2], querem_arma=[j2])
    assert [(c.jogador, c.item) for c in coletas] == [(j2, espada)]
    assert gerador.itens == []


def test_pegada_no_mesmo_quadro():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa)
    coracao = ItemNoChao("coracao_vermelho", (512, 100))
    gerador.itens = [coracao]
    j1 = JogadorFalso((500, 100))
    j2 = JogadorFalso((524, 100))
    coletas, conflitos = gerador.coletar([j1, j2])
    assert coletas == []
    assert len(conflitos) == 1 and conflitos[0][0] is coracao
    assert gerador.itens == []                                   # o item some


def test_reiniciar():
    mapa = criar_mapa_1()
    gerador = GeradorItens(mapa, random.Random(6))
    avancar(gerador, 20, jogadores_iniciais(mapa))
    gerador.reiniciar()
    assert gerador.itens == [] and gerador.tempo == 0 and gerador.permitir_coracoes


def test_desenho_sem_erros():
    tela = pygame.Surface((1024, 640))
    criar_mapa_1().draw(tela, depuracao=True)
    for tipo in ("espada", "escudo", "arco", "coracao_vermelho", "coracao_verde", "velocidade", "pocao"):
        ItemNoChao(tipo, (300, 300), 1.0).draw(tela)
        ItemNoChao(tipo, (300, 300)).draw(tela)


if __name__ == "__main__":
    testes = [(nome, f) for nome, f in sorted(globals().items())
              if nome.startswith("test_") and callable(f)]
    for nome, teste in testes:
        teste()
        print(f"ok  {nome}")
    print(f"\n{len(testes)} testes passaram.")
