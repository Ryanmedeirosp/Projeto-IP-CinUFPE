# AssaCin's Creed

Projeto desenvolvido para a disciplina de **Introdução à Programação — CIn/UFPE (2026.2)**.

## Sobre o jogo

**AssaCin's Creed** é um jogo 2D local para dois jogadores, que compartilham o mesmo teclado. Cada jogador percorre uma arena com paredes, coleta itens e tenta terminar a partida com a maior quantidade de moedas.

A partida tem duração de **60 segundos**. Quando o tempo termina, vence quem tiver coletado mais moedas. Se os dois jogadores tiverem a mesma quantidade, o resultado é empate.

Atualmente, os itens disponíveis são moedas, espadas e arcos. Os três tipos aparecem nos contadores individuais da interface. Espadas e arcos são coletáveis contabilizados, mas o sistema de combate e o uso funcional das armas ainda não estão integrados nesta versão.

## Estado atual e escopo

Funcionalidades presentes no código:

- Janela 2D com menu principal, partida, pausa e tela de resultado.
- Dois jogadores controlados pelo mesmo teclado.
- Movimento em oito direções, com normalização da diagonal.
- Colisão dos jogadores com as paredes e os limites da arena.
- Arena construída a partir de uma matriz de texto e exibida por uma imagem PNG correspondente.
- Geração de moedas, espadas e arcos em posições livres da arena.
- Coleta por contato e contadores separados para cada jogador e tipo de item.
- Cronômetro de 60 segundos e decisão do resultado por quantidade de moedas.
- Reinício da partida e retorno ao menu principal.

Ainda não fazem parte do fluxo funcional desta versão:

- Combate, ataques, dano, vida e eliminação de jogadores.
- Efeitos funcionais das armas coletadas.
- Desempate por vida.
- Integração do sistema de áudio ao fluxo principal do jogo.
- Uso de sprites de personagens e itens na partida: jogadores e coletáveis ainda são desenhados com formas geométricas.

O código de áudio (`audio.py`) e funções de carregamento/cache de sprites (`graphics.py`) já existem, mas isso não significa que todos esses recursos estejam integrados ao jogo. O sistema de combate está em desenvolvimento pela equipe.

## Regras da partida

1. Dois jogadores iniciam em posições diferentes da arena.
2. Os jogadores movimentam-se simultaneamente e coletam itens encostando neles.
3. Os itens disponíveis são moedas, espadas e arcos.
4. A interface mostra a quantidade coletada de cada tipo por jogador.
5. A partida termina quando o cronômetro chega a zero.
6. Ao fim do tempo, vence quem tiver mais moedas; se houver igualdade, ocorre empate.

> Nesta versão, apenas as moedas determinam o vencedor. Espadas e arcos são contabilizados, mas ainda não alteram o combate nem a pontuação final.

## Como executar

### Requisitos

- Python 3
- Pygame 2.6.1 (listado em `requirements.txt`)

### Instalação e execução

Clone o repositório e entre na pasta:

```bash
git clone https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE.git
cd Projeto-IP-CinUFPE
```

Crie e ative um ambiente virtual (opcional, mas recomendado):

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

No Linux ou macOS, a ativação é:

```bash
source .venv/bin/activate
```

Instale as dependências e execute:

```bash
pip install -r requirements.txt
python main.py
```

## Controles

### Durante a partida

| Jogador | Movimentação |
|---|---|
| Jogador 1 | W, A, S, D |
| Jogador 2 | Setas direcionais |

- `ESC`: pausa a partida.
- Na tela de pausa, `ESC` ou a opção **Continuar** retoma o jogo.

### Nos menus

- `W` ou seta para cima: seleciona a opção anterior.
- `S` ou seta para baixo: seleciona a próxima opção.
- `Enter` ou `Espaço`: confirma a opção selecionada.
- O menu também aceita seleção e clique com o mouse.

## Arquitetura e organização do código

O projeto está organizado em módulos Python na raiz do repositório. As configurações compartilhadas ficam em `settings.py`; os recursos externos ficam em `assets/`; documentação complementar fica em `docs/`; e os testes automatizados ficam em `testes/`.

### Estrutura de pastas

```text
Projeto-IP-CinUFPE/
├── arena.py                 # mapa, paredes, colisões e posições livres
├── audio.py                 # carregamento e controle de músicas e efeitos
├── collectible.py           # itens coletáveis e geração/coleta
├── game.py                  # composição e atualização da partida; regra de vencedor
├── graphics.py              # carregamento/cache de sprites e renderização de texto
├── hud.py                   # informações e contadores exibidos durante a partida
├── main.py                  # inicialização, loop principal e estados da aplicação
├── menu.py                  # menus e créditos
├── player.py                # estado, movimento, coleta e desenho dos jogadores
├── settings.py              # configurações, cores e controles
├── requirements.txt         # dependências Python
├── assets/
│   ├── audio/               # músicas e efeitos sonoros WAV
│   ├── fonts/               # espaço reservado para fontes
│   ├── images/              # espaço reservado para imagens/sprites
│   └── maps/
│       ├── arena.png        # imagem visual da arena
│       └── arena.txt        # matriz usada para colisões
├── docs/                    # decisões, checkpoints, tarefas, Git e apresentação
├── testes/
│   ├── test_arena.py        # testes da matriz, colisões, posições e cache
│   └── test_game.py         # testes da regra de encerramento por tempo
└── tools/
    └── generate_assets.py   # ferramenta de geração de recursos
```

### Responsabilidade dos módulos

| Módulo | Responsabilidade |
|---|---|
| `main.py` | Inicializa o Pygame e controla os estados `menu`, `jogo`, `pausa`, `resultado` e `sair`. Processa eventos, atualiza a partida e desenha a tela. |
| `game.py` | Cria os dois jogadores, o gerenciador de itens e a HUD; atualiza os sistemas da partida e decide o vencedor quando o tempo acaba. |
| `arena.py` | Lê e valida a matriz `arena.txt`, carrega `arena.png`, identifica paredes e chão, verifica colisões e encontra posições livres para itens. |
| `player.py` | Armazena os dados de cada jogador, interpreta os controles, movimenta o personagem, impede que atravesse paredes e mantém os contadores de itens. |
| `collectible.py` | Representa moedas, espadas e arcos; gera itens em posições livres, detecta coleta e atualiza os itens existentes. |
| `hud.py` | Desenha os nomes dos jogadores, os contadores de moedas/espadas/arcos e o cronômetro. |
| `menu.py` | Implementa menus navegáveis por teclado e mouse e uma tela de créditos. |
| `settings.py` | Centraliza dimensões da tela e arena, velocidade e tamanho dos jogadores, parâmetros de geração, duração, cores e controles. |
| `graphics.py` | Fornece carregamento com cache de imagens, cache de texto e funções auxiliares para sprites. |
| `audio.py` | Carrega efeitos e músicas, controla volume e oferece métodos para reproduzir áudio. A integração com o fluxo principal ainda está pendente. |

### Configurações principais

As configurações são organizadas em classes `dataclass` imutáveis (`frozen=True`) em `settings.py`. Os módulos importam instâncias compartilhadas, como `TELA`, `ARENA`, `JOGADOR`, `COLETAVEIS`, `PARTIDA`, `SOM` e `CORES`.

| Parâmetro | Valor atual |
|---|---:|
| Resolução inicial | 960 × 720 pixels |
| Taxa-alvo | 60 FPS |
| Limite de `delta_tempo` usado na simulação | 0,05 s |
| Arena | 25 × 15 células |
| Tamanho de cada célula | 36 pixels |
| Velocidade dos jogadores | 190 pixels/s |
| Duração da partida | 60 segundos |
| Moedas iniciais | 6 |
| Limite de moedas no mapa | 12 |
| Intervalo de geração de moedas | 2 segundos |
| Intervalo de geração de armas | 5 segundos |

O tempo real decorrido (`elapsed`) é usado para descontar o cronômetro. O `delta_tempo` limitado é usado na atualização do movimento e dos itens, evitando deslocamentos muito grandes em quadros lentos.

### Fluxo de estados da aplicação

```mermaid
flowchart TD
    A[Menu principal] -->|Jogar| B[Partida]
    B -->|ESC| C[Pausa]
    C -->|Continuar ou ESC| B
    C -->|Reiniciar| B
    B -->|Tempo esgotado| D[Resultado]
    D -->|Jogar novamente| B
    D -->|Menu principal| A
    A -->|Sair| E[Encerrar]
```

### Relação entre os principais objetos

```mermaid
classDiagram
    class App
    class Game
    class Arena
    class Player
    class ItemManager
    class Collectible
    class HUD
    class Menu
    App --> Arena
    App --> Game
    App --> Menu
    Game --> Arena
    Game "1" --> "2" Player
    Game --> ItemManager
    Game --> HUD
    ItemManager "1" --> "*" Collectible
```

## Conceitos de programação utilizados

| Conceito | Aplicação no projeto |
|---|---|
| Classes e objetos | `App`, `Game`, `Arena`, `Player`, `ItemManager`, `Collectible`, `HUD` e `Menu` organizam dados e comportamentos. |
| Encapsulamento | Cada classe mantém os dados e métodos relacionados à sua responsabilidade. |
| Composição | `Game` reúne jogadores, arena, gerenciador de itens e HUD; `ItemManager` administra vários objetos `Collectible`. |
| Módulos e importação | O código é dividido em arquivos especializados que compartilham configurações e classes por `import`. |
| Condicionais | São usadas para tratar eventos, estados da aplicação, controles, colisões, tipos de itens e resultado da partida. |
| Laços de repetição | O loop principal mantém a aplicação em execução; laços percorrem eventos, jogadores, itens e células da matriz. |
| Listas e dicionários | Listas armazenam jogadores, itens, paredes e opções; dicionários armazenam contadores e controles. |
| Funções | Funções como `decide_winner()` e `validar_matriz()` separam operações que podem ser testadas independentemente. |

## Testes automatizados

Os testes usam a biblioteca `unittest`.

- `test_arena.py`: verifica dimensões e conectividade da matriz, dimensões da imagem da arena, linha de visão, posições livres, posições iniciais e cache de sprites.
- `test_game.py`: verifica se a partida continua antes do fim do tempo, vitória de cada jogador por moedas e empate por quantidade igual de moedas.

Para executar todos os testes a partir da raiz do projeto:

```bash
python -m unittest discover -s testes
```

## Ferramentas e bibliotecas

| Ferramenta | Uso no projeto |
|---|---|
| Python 3 | Linguagem de programação. |
| Pygame 2.6.1 | Janela, eventos, teclado, desenho 2D, retângulos, colisões, relógio e áudio. |
| Git e GitHub | Versionamento, colaboração por branches e revisão por pull requests. |
| `unittest` | Implementação e execução dos testes automatizados. |

## Equipe e divisão de trabalho

A equipe é formada por Tiago Leal, Pedro Arthur, Davi Ferro, Ryan Medeiros, Daniel Barros e Lucas Rangel. A distribuição detalhada das responsabilidades está registrada em [`docs/divisao_tarefas.md`](docs/divisao_tarefas.md).

> **Revisão necessária antes da entrega:** o arquivo `docs/divisao_tarefas.md` ainda contém caminhos e responsabilidades da arquitetura anterior. A tabela de contribuições deve ser conferida pelo grupo e atualizada para refletir as entregas efetivas da versão atual.

## Documentação complementar

- [`docs/divisao_tarefas.md`](docs/divisao_tarefas.md): divisão de responsabilidades (precisa ser atualizada para a arquitetura atual).
- [`docs/decisoes.md`](docs/decisoes.md): registro de decisões do grupo.
- [`docs/fluxo_git.md`](docs/fluxo_git.md): fluxo de trabalho com Git e GitHub.
- [`docs/checkpoints.md`](docs/checkpoints.md): registro dos checkpoints.
- [`docs/apresentacao.md`](docs/apresentacao.md): roteiro sugerido para a apresentação.
- [`testes/README.md`](testes/README.md): instruções e descrição dos testes.

## Desafios, erros e lições aprendidas

Esta seção deve ser preenchida pela equipe com exemplos reais do desenvolvimento: principais dificuldades técnicas, erros encontrados, como foram resolvidos e o que o grupo aprendeu com o trabalho colaborativo e a integração dos módulos.

## Capturas de tela

Adicionar capturas da versão atual do jogo em [`docs/screenshots/`](docs/screenshots/) e incluí-las aqui antes da entrega final.

## Entregas finais

Antes da entrega, conferir os links do repositório, do relatório e dos slides na planilha da disciplina, além de atualizar os registros dos checkpoints.
