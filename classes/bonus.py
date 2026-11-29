# classes/bonus.py
# Dono: Ryan
# Bônus temporários (velocidade e poção).
#
# Um único mecanismo de bônus: multiplicadores + validade (GDD 10 e 12).
#   - velocidade: velocidade x1,25 e cadência dos ataques normais x0,75 por 8 s
#   - pocao: todo dano causado x1,3 por 10 s
# Bônus não acumulam: pegar de novo renova a duração (use renovar()).
#
# Obs.: o tempo é contado com um float porque o Temporizador (Pedro) ainda
# não está implementado. Trocar por Temporizador quando estiver pronto.
from configuracao import (
    BONUS_VELOCIDADE_MULT, BONUS_VELOCIDADE_MULT_CADENCIA, BONUS_VELOCIDADE_DURACAO,
    POCAO_MULT, POCAO_DURACAO,
)


class Bonus:
    # tipo -> (duração, multiplicadores)
    DEFINICOES = {
        "velocidade": (BONUS_VELOCIDADE_DURACAO, {
            "velocidade": BONUS_VELOCIDADE_MULT,
            "cadencia": BONUS_VELOCIDADE_MULT_CADENCIA,
        }),
        "pocao": (POCAO_DURACAO, {
            "dano": POCAO_MULT,
        }),
    }

    def __init__(self, tipo):
        if tipo not in Bonus.DEFINICOES:
            raise ValueError(f"tipo de bônus desconhecido: {tipo!r}")
        self.tipo = tipo
        self.duracao, multiplicadores = Bonus.DEFINICOES[tipo]
        self._multiplicadores = dict(multiplicadores)
        self.restante = self.duracao

    def update(self, dt):
        self.restante = max(0.0, self.restante - dt)

    @property
    def ativo(self):
        return self.restante > 0

    def renovar(self):
        """Volta a duração ao total (pegar o mesmo bônus de novo)."""
        self.restante = self.duracao

    def multiplicador(self, atributo):
        """Multiplicador de `atributo` ("velocidade", "cadencia", "dano"); 1.0 se não afeta ou expirou."""
        if not self.ativo:
            return 1.0
        return self._multiplicadores.get(atributo, 1.0)


def adicionar_bonus(bonus_ativos, tipo):
    """Ativa o bônus `tipo` em `bonus_ativos` (dict tipo -> Bonus), renovando se já existe."""
    if tipo in bonus_ativos:
        bonus_ativos[tipo].renovar()
    else:
        bonus_ativos[tipo] = Bonus(tipo)
    return bonus_ativos[tipo]


def atualizar_bonus(bonus_ativos, dt):
    """Avança todos os bônus e remove os que expiraram."""
    for tipo in list(bonus_ativos):
        bonus_ativos[tipo].update(dt)
        if not bonus_ativos[tipo].ativo:
            del bonus_ativos[tipo]


def multiplicador_total(bonus_ativos, atributo):
    """Produto dos multiplicadores de `atributo` de todos os bônus ativos."""
    total = 1.0
    for bonus in bonus_ativos.values():
        total *= bonus.multiplicador(atributo)
    return total
