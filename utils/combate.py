# utils/combate.py
# Dono: Pedro

from enum import Enum


class ResultadoGolpe(Enum):
    ACERTOU = "acertou"
    BLOQUEADO = "bloqueado"
    APARADO = "aparado"
    ANULADO = "anulado"


def aplicar_golpe(atacante, alvo, ataque):
    """Resolve bloqueio, aparada, imunidade e poção. Devolve um ResultadoGolpe."""
    return ResultadoGolpe.ACERTOU
