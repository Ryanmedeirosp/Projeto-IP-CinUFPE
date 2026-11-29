# classes/

Aqui ficam as **classes que representam os objetos do jogo**. É a parte que mostra a Orientação a Objetos, que é requisito obrigatório do projeto.

Regra: **um arquivo por classe**, com o nome do arquivo igual ao da classe em `snake_case` (`contador_coletaveis.py` → `class ContadorColetaveis`).

## Classes do projeto

Situação: **código** = já implementado; **esqueleto** = só as assinaturas, para os outros programarem contra elas; **cabeçalho** = ainda não implementado.

| Arquivo | Classe | Dono | Situação |
|---|---|---|---|
| `jogo.py` | `Jogo` | Davi | código (laço principal e desenho) |
| `interface.py` | `Interface` | Davi | cabeçalho |
| `jogador.py` | `Jogador` | Tiago | código (movimento, direção); métodos de combate são esqueleto |
| `guerreiro.py`, `arqueiro.py`, `tanque.py` | classes de personagem | Tiago | cabeçalho |
| `temporizador.py` | `Temporizador` | Pedro | esqueleto |
| `ataque.py` | `Ataque` | Pedro | código |
| `vida.py`, `escudo.py` | `Vida`, `Escudo` | Pedro | cabeçalho |
| `arma.py` | `Arma` (base) | Daniel | esqueleto |
| `punhos.py`, `espada.py` | `Punhos`, `Espada` | Daniel | cabeçalho |
| `arco.py`, `flecha.py` | `Arco`, `Flecha` | Lucas | cabeçalho |
| `mapa.py` | `Mapa` | Ryan | esqueleto |
| `item_no_chao.py`, `bonus.py` | `ItemNoChao`, `Bonus` | Ryan | cabeçalho |
| `contador_coletaveis.py` | `ContadorColetaveis` | Ryan | esqueleto |

## Convenções
- `update(dt)` atualiza um objeto com o tempo (`dt` em segundos) e `draw(tela)` o desenha. São os nomes do Pygame.
- O `Jogador` herda de `pygame.sprite.Sprite`: o `Jogo` chama `update(dt)` pelo `Group` e `draw(tela)` em um laço.
- As assinaturas dos métodos (seção 5 do roadmap) são um contrato entre as pessoas do grupo. **Avisar a equipe antes de mudar qualquer assinatura.**
- Um dono por arquivo. Quem precisar mudar o arquivo de outra pessoa pede ao dono ou abre um pull request pequeno.

## Conceitos de OO que devem aparecer (citar no relatório)
- **Classes e objetos**: cada elemento do jogo é uma instância.
- **Herança**: `Jogador` herda de `Sprite`; as armas herdam de `Arma`; as classes de personagem herdam de `Jogador` **(planejado)**.
- **Polimorfismo**: cada arma sobrescreve o que acontece ao apertar, soltar e carregar o botão **(planejado)**.
- **Encapsulamento**: cada classe cuida dos próprios dados (por exemplo, só `ContadorColetaveis` altera os contadores) **(planejado)**.
- **Composição**: `Jogo` possui os jogadores, o mapa, os itens e as flechas; cada `Jogador` possui uma arma **(planejado)**.