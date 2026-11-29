# classes/ataque.py
# Dono: Pedro
# Dados de um ataque.


class Ataque:
    def __init__(self, dano, atordoamento=0.0, custo_durabilidade=1,
                 ignora_bloqueio=False, ignora_aparada=False,
                 corpo_a_corpo=True, empurrao=0.0):
        self.dano = dano
        self.atordoamento = atordoamento          # segundos
        self.custo_durabilidade = custo_durabilidade
        self.ignora_bloqueio = ignora_bloqueio
        self.ignora_aparada = ignora_aparada
        self.corpo_a_corpo = corpo_a_corpo
        self.empurrao = empurrao                  # pixels

    def __repr__(self):
        campos = ", ".join(f"{nome}={valor!r}" for nome, valor in vars(self).items())
        return f"Ataque({campos})"

    def __eq__(self, outro):
        if not isinstance(outro, Ataque):
            return NotImplemented
        return vars(self) == vars(outro)
