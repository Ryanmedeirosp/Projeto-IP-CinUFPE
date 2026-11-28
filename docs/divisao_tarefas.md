# Divisão de tarefas

O relatório precisa dizer **quem fez o quê**. Mantenham esta tabela atualizada durante o projeto (não só no final), porque também ajuda na avaliação 360° entre os colegas.

O grupo deve ter de 5 a 6 integrantes.

| Integrante | Login / GitHub | Responsabilidades | Arquivos principais |
|---|---|---|---|
| Tiago Leal | Sttoch | Núcleo do jogador, entrada por botões, classes Guerreiro, Arqueiro e Tanque; integração dos pull requests | `classes/jogador.py`, `classes/guerreiro.py`, `classes/arqueiro.py`, `classes/tanque.py` |
| Pedro Arthur | pacszin | Combate (`aplicar_golpe` e matriz de defesa), vida, escudo, temporizador e testes | `utils/combate.py`, `classes/vida.py`, `classes/ataque.py`, `classes/escudo.py`, `classes/temporizador.py`, `testes/test_combate.py` |
| Davi Ferro | dcf-dev | Fluxo do jogo (rodadas, melhor de 3), interface e menus | `main.py`, `classes/jogo.py`, `classes/interface.py` |
| Ryan Medeiros | ryanmedeirosp | Arena, colisões, itens no chão, bônus e contador de coletáveis | `classes/mapa.py`, `classes/item_no_chao.py`, `classes/bonus.py`, `classes/contador_coletaveis.py`, `utils/colisao.py`, `testes/test_mapa.py` |
| Daniel Barros | dsbl2 | Armas corpo a corpo e geometria; depois arte | `classes/arma.py`, `classes/punhos.py`, `classes/espada.py`, `utils/geometria.py`, `assets/images/` |
| Lucas Rangel | lucasnobre903 | Arco e flechas, configuração e documentação | `classes/arco.py`, `classes/flecha.py`, `configuracao.py`, `README.md`, `docs/` |

## Sugestão de divisão
- **Jogador e movimento**: `classes/jogador.py` e as três classes de personagem
- **Combate e defesa**: `utils/combate.py`, `classes/vida.py`, `classes/escudo.py`
- **Armas**: `classes/arma.py`, `punhos.py`, `espada.py`, `arco.py`, `flecha.py`
- **Coletáveis e contador**: `classes/item_no_chao.py`, `bonus.py`, `contador_coletaveis.py`
- **Loop do jogo, interface e colisões**: `classes/jogo.py`, `classes/interface.py`, `utils/colisao.py`, `main.py`
- **Arte e som**: `assets/` e `utils/assets.py`
- **Documentação e apresentação**: `README.md`, `docs/`, slides

## Ordem recomendada
Primeiro os **requisitos mínimos** (jogador + 3 tipos de coletáveis + contador por tipo na tela, tudo em OO). Só depois os extras (classes, armas especiais, menu, sons, mapas extras).
