# AssaCIn's Creed

Projeto da disciplina de **Introdução à Programação — CIn/UFPE (2026.2)**.

Este README é o **relatório do projeto**, reunindo informações sobre seu desenvolvimento, funcionamento, arquitetura e conceitos de programação utilizados.

---

## 🎯 Sobre o projeto

**AssaCIn's Creed** é um jogo competitivo local em 2D, com visão superior (*top-down*), desenvolvido em Python utilizando a biblioteca Pygame. O jogo permite que dois jogadores disputem uma partida simultaneamente, compartilhando o mesmo teclado e utilizando controles independentes.

A partida acontece em uma arena composta por corredores, paredes e áreas livres. Durante o confronto, os jogadores precisam explorar o cenário e coletar diferentes tipos de itens que aparecem periodicamente pelo mapa.

O sistema de coletáveis contempla três tipos de objetos: moedas, espadas e arcos. Cada jogador possui contadores individuais para acompanhar a quantidade de cada item coletado, exibidos na interface durante a partida.

A versão atual concentra-se na movimentação dos jogadores, na exploração da arena e na coleta de recursos. O sistema de combate com armas, incluindo a utilização de espada e arco, faz parte do escopo planejado e ainda precisa ser implementado e integrado.

**Objetivo do jogador:** coletar o maior número possível de moedas antes do término do cronômetro. Ao final da partida, vence quem tiver coletado mais moedas; caso os dois jogadores tenham a mesma quantidade, o resultado é um empate.

### Estado atual

O projeto possui uma aplicação funcional com menu principal, opções de volume, créditos, partida, pausa e tela de resultado. A navegação entre essas telas permite iniciar uma partida, interrompê-la, reiniciá-la ou retornar ao menu principal.

Durante a partida, dois jogadores se movimentam simultaneamente pela arena, utilizando WASD e as setas do teclado. A movimentação considera o tempo decorrido entre os quadros (*delta time*), normaliza o deslocamento diagonal e verifica colisões com as paredes do cenário. Os testes de colisão dos eixos horizontal e vertical são realizados separadamente, permitindo que os personagens deslizem pelos obstáculos quando possível.

A arena utiliza uma matriz de células para representar paredes e áreas livres, acompanhada de uma imagem correspondente ao mapa. Essa separação permite utilizar a matriz para verificar colisões e a imagem para representar visualmente o cenário. O sistema também identifica posições válidas para o surgimento dos itens, mantendo uma distância mínima dos jogadores e dos demais coletáveis.

O sistema de coletáveis contempla moedas, espadas e arcos. Alguns itens já aparecem inicialmente no cenário, enquanto outros são gerados periodicamente. A coleta acontece por meio do contato entre o jogador e o objeto, atualizando o contador individual correspondente.

A interface HUD apresenta os nomes dos jogadores, seus controles, a quantidade coletada de cada tipo de item e o cronômetro da partida. Os jogadores ainda são representados por retângulos coloridos, enquanto os coletáveis utilizam formas geométricas provisórias.

A partida possui duração de 60 segundos. Quando o cronômetro chega a zero, a função `decide_winner()` compara a quantidade de moedas coletadas pelos jogadores e determina o vencedor ou um empate. O resultado é apresentado em uma tela própria, que permite iniciar uma nova partida ou retornar ao menu principal.

O projeto também possui um sistema de áudio integrado à aplicação. Ele permite controlar o volume, reproduzir músicas de fundo de acordo com a tela atual e executar efeitos sonoros associados à coleta de itens e ao encerramento da partida.

Os parâmetros do jogo, incluindo dimensões da janela, velocidade dos jogadores, duração da partida, configurações de geração dos coletáveis, cores e volume, estão centralizados em `settings.py`.

O sistema de combate com armas, o gerenciamento de projéteis e os ataques que afetam os jogadores ainda estão pendentes de implementação e integração nesta versão.

### Requisitos mínimos (obrigatórios)

O projeto contempla os requisitos mínimos definidos para a atividade:

- [x] Sistema interativo em ambiente **2D** — jogo competitivo local em uma arena com visão superior, desenvolvido utilizando Pygame.
- [x] O usuário **controla um objeto** para coletar outros objetos na tela — cada jogador controla um personagem que se movimenta pela arena e coleta itens.
- [x] No mínimo **três tipos distintos de coletáveis** — moedas, espadas e arcos.
- [x] Registro da **quantidade coletada de cada tipo**, exibida ao usuário — cada jogador possui contadores individuais, apresentados na interface HUD.
- [x] Código estruturado com **Orientação a Objetos**.
- [x] Desenvolvido exclusivamente em **Python**.

> Os requisitos acima correspondem às funcionalidades presentes na versão da branch de desenvolvimento. Os recursos adicionais planejados devem ser diferenciados daqueles efetivamente implementados.

---

## 👥 Equipe

| Nome | GitHub | Login CIn |
|---|---|---|
| Tiago Leal | Sttoch | tlbs |
| Pedro Arthur | pacszin | pacs |
| Davi Ferro | dcf-dev | dcf |
| Ryan Medeiros | ryanmedeirosp | rmp4 |
| Daniel Barros | dsbl2 | dsbl2 |
| Lucas Rangel | lucasnobre903 | lrn2 |

---

## ▶️ Como executar

1. Ter o **Python 3.10 ou superior** instalado.
2. Clonar o repositório:

   ```bash
   git clone https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE.git
   cd Projeto-IP-CinUFPE
   ```

3. (Opcional) Criar e ativar um ambiente virtual:

   ```bash
   python -m venv .venv
   .venv\Scripts\activate      # Windows
   source .venv/bin/activate   # Linux / Mac
   ```

4. Instalar as dependências:

   ```bash
   pip install -r requirements.txt
   ```

5. Executar o jogo:

   ```bash
   python main.py
   ```

### Controles

| Tecla | Ação |
|---|---|
| W A S D | Movimentar o jogador 1 |
| Setas | Movimentar o jogador 2 |
| ESC | Abrir o menu de pausa durante a partida |
| ↑ / ↓ ou W / S | Navegar pelas opções dos menus |
| ENTER ou ESPAÇO | Confirmar a opção selecionada |
| Mouse | Selecionar e clicar nas opções dos menus |
| ← / → ou A / D | Ajustar o volume na tela de opções |
| Fechar a janela | Sair do jogo |

---

## 📸 Capturas de tela

Adicionar aqui as capturas do jogo em funcionamento. As imagens devem ser armazenadas em [`docs/screenshots/`](docs/screenshots/).

<!-- Exemplo:
![Menu principal](docs/screenshots/01_menu.png)
![Gameplay](docs/screenshots/02_gameplay.png)
![Tela de resultado](docs/screenshots/03_resultado.png)
-->

---

## 🏗️ Arquitetura do projeto

O projeto utiliza uma estrutura modular, na qual cada arquivo concentra responsabilidades específicas da aplicação. Os módulos são organizados de modo a separar a lógica da partida, a movimentação dos jogadores, o gerenciamento da arena, a geração de coletáveis, a interface e os recursos externos.

Os identificadores de classes, funções e variáveis seguem os nomes utilizados no código, predominantemente em inglês. Os textos apresentados ao jogador estão em português.

### Estrutura do projeto

A estrutura atual separa os arquivos de código dos recursos externos, testes, documentação e ferramentas auxiliares.

```txt
Projeto-IP-CinUFPE/
├── assets/                      # Recursos externos do jogo
│   ├── audio/                   # Músicas e efeitos sonoros
│   │   ├── README.md
│   │   ├── battle_music.wav
│   │   ├── bow.wav
│   │   ├── coin.wav
│   │   ├── hit.wav
│   │   ├── menu_music.wav
│   │   ├── pickup.wav
│   │   ├── sword.wav
│   │   └── victory.wav
│   ├── fonts/                   # Fontes externas
│   │   └── README.md
│   ├── images/                  # Imagens e sprites
│   │   └── README.md
│   ├── maps/                    # Recursos da arena
│   │   ├── README.md
│   │   ├── arena.png
│   │   └── arena.txt
│   └── README.md
├── docs/                        # Documentação do projeto
│   ├── screenshots/             # Capturas de tela
│   │   └── README.md
│   ├── README.md
│   ├── apresentacao.md
│   ├── checkpoints.md
│   ├── decisoes.md
│   ├── divisao_tarefas.md
│   └── fluxo_git.md
├── testes/                      # Testes automatizados
│   ├── README.md
│   ├── test_arena.py            # Testes da arena e dos recursos gráficos
│   └── test_game.py             # Testes das regras de encerramento
├── tools/                       # Ferramentas auxiliares
│   └── generate_assets.py       # Geração da imagem da arena
├── arena.py                     # Mapa, paredes, colisões e posições livres
├── audio.py                     # Reprodução de músicas e efeitos sonoros
├── collectible.py               # Coletáveis, geração e coleta de itens
├── game.py                      # Integração dos sistemas e regras da partida
├── graphics.py                  # Carregamento e gerenciamento de recursos gráficos
├── hud.py                       # Interface durante a partida
├── main.py                      # Aplicação principal e fluxo entre telas
├── menu.py                      # Menus, opções, créditos e resultado
├── player.py                    # Jogadores e movimentação
├── settings.py                  # Configurações gerais do jogo
├── requirements.txt             # Dependências do projeto
└── README.md                    # Este relatório
```

As pastas `assets/fonts/` e `assets/images/` estão reservadas para recursos gráficos adicionais. Na versão atual, os jogadores e os coletáveis ainda utilizam representações geométricas provisórias. A imagem da arena é gerada a partir da matriz textual presente em `assets/maps/arena.txt`.

### Responsabilidade dos módulos

- **`main.py` — Aplicação:** contém a classe `App`, responsável por inicializar o Pygame, criar a janela, configurar as fontes, instanciar os sistemas necessários, gerenciar os eventos e controlar o ciclo principal da aplicação. Também coordena a navegação entre menu, opções, créditos, partida, pausa e resultado.

- **`game.py` — Partida:** contém a classe `Game`, responsável por integrar os jogadores, a arena, os coletáveis e a HUD. Atualiza os elementos da partida, controla o temporizador e utiliza a função `decide_winner()` para determinar o resultado ao término do tempo.

- **`player.py` — Jogadores:** contém a classe `Player`, responsável pelos dados individuais dos jogadores, incluindo posição, direção, controles, retângulo de colisão e contadores de coletáveis. Também implementa a movimentação, a normalização diagonal e a verificação de colisões com a arena.

- **`arena.py` — Arena:** contém a classe `Arena`, responsável por carregar a imagem e interpretar a matriz do mapa. Armazena as paredes e posições livres, verifica colisões e identifica posições válidas para o surgimento dos coletáveis.

- **`collectible.py` — Coletáveis:** reúne as classes `Collectible`, `Intervalo` e `ItemManager`. São responsáveis pela representação dos objetos, controle dos intervalos de geração, aparecimento periódico dos itens e identificação do jogador que realiza a coleta.

- **`hud.py` — Interface da partida:** contém a classe `HUD`, responsável por desenhar as informações dos jogadores, os contadores individuais de coletáveis, o cronômetro e as instruções apresentadas durante a partida.

- **`menu.py` — Telas e menus:** reúne as classes `Tela`, `Menu`, `Opcao`, `TelaResultado` e `Creditos`, responsáveis pela apresentação das telas, navegação por teclado e mouse, seleção de opções, pausa e exibição do resultado.

- **`audio.py` — Áudio:** contém a classe `Audio`, responsável por carregar e reproduzir músicas e efeitos sonoros. Também controla o volume geral e os níveis de volume da música e dos efeitos.

- **`graphics.py` — Recursos gráficos:** reúne funções auxiliares para carregar imagens, armazenar recursos em cache, renderizar textos e obter referências a sprites de jogadores, itens e elementos da interface.

- **`settings.py` — Configurações:** centraliza os parâmetros da aplicação em classes de configuração, incluindo dimensões da janela, arena, jogadores, coletáveis, cores, áudio, fontes, menus, interface e telas de resultado.

- **`tools/generate_assets.py` — Geração de recursos:** script auxiliar que gera a imagem PNG da arena a partir da matriz textual `assets/maps/arena.txt`, mantendo o alinhamento entre a representação visual e as colisões.

### Convenções entre módulos

- Os objetos que possuem atualização ao longo da partida utilizam métodos como `update(delta_tempo)`, enquanto os elementos visuais possuem métodos como `draw(superficie)`.
- A classe `App` coordena os estados da aplicação, enquanto a classe `Game` concentra a lógica e a integração dos sistemas utilizados durante uma partida.
- A movimentação dos jogadores utiliza o tempo entre quadros, representado por `delta_tempo`, para calcular os deslocamentos em pixels por segundo.
- O valor de `delta_tempo` utilizado nas atualizações é limitado a `0.05` segundo, evitando deslocamentos excessivos em quadros muito lentos.
- O tempo real decorrido, denominado `elapsed`, é utilizado separadamente no temporizador da partida, evitando que a limitação de `delta_tempo` altere a duração do cronômetro.
- A movimentação diagonal é normalizada para impedir que o jogador se desloque mais rapidamente ao pressionar duas direções simultaneamente.
- Os testes de colisão horizontal e vertical são realizados separadamente, permitindo que o jogador deslize pelas paredes quando somente um dos eixos apresenta colisão.
- As configurações compartilhadas entre módulos ficam centralizadas em `settings.py`, reduzindo a repetição de valores e facilitando alterações nos parâmetros do jogo.
- Os módulos possuem responsabilidades específicas, permitindo que sejam desenvolvidos e testados separadamente antes de sua integração.

### Diagrama de classes

```mermaid
classDiagram
    class App
    class Game
    class Arena
    class Player
    class ItemManager
    class Collectible
    class Intervalo
    class HUD
    class Audio
    class Tela
    class Menu
    class Opcao
    class TelaResultado
    class Creditos

    App --> Game
    App --> Menu
    App --> TelaResultado
    App --> Creditos
    App --> Audio

    Game --> Arena
    Game --> Player
    Game --> ItemManager
    Game --> HUD

    ItemManager --> Collectible
    ItemManager --> Intervalo

    Menu --|> Tela
    TelaResultado --|> Menu
    Creditos --|> Tela
    Menu --> Opcao
```

O diagrama representa as principais relações entre as classes presentes na versão atual. A classe `App` coordena a aplicação e a navegação entre as telas, enquanto `Game` integra os sistemas utilizados durante a partida.

O sistema de combate e o gerenciamento de projéteis ainda não estão representados, pois não fazem parte da implementação integrada nesta versão.

---

## 🧰 Ferramentas, bibliotecas e frameworks

| Ferramenta | Para que foi usada | Por que escolhemos |
|---|---|---|
| Python 3.10+ | Linguagem de programação do projeto | Linguagem utilizada para implementar a lógica da aplicação e obrigatória na disciplina |
| Pygame 2.6.1 | Janela, desenho 2D, teclado, colisões, relógio e áudio | Biblioteca de jogos 2D em Python, adequada ao projeto e com documentação disponível |
| Git | Versionamento do código | Permite acompanhar alterações, organizar o trabalho e recuperar versões anteriores |
| GitHub | Hospedagem do repositório e colaboração | Permite trabalhar com branches, pull requests e revisão das alterações da equipe |
| `unittest` | Testes automatizados | Biblioteca padrão do Python utilizada para verificar regras da partida, funcionamento da arena e recursos gráficos |

---

## 🧑‍🤝‍🧑 Divisão de trabalho

A equipe dividiu o desenvolvimento em módulos, de acordo com as responsabilidades definidas na apostila. A tabela abaixo apresenta as principais áreas atribuídas aos integrantes. O acompanhamento detalhado das tarefas, das pendências e das evidências de implementação está em [`docs/divisao_tarefas.md`](docs/divisao_tarefas.md).

| Integrante | Módulos principais | Responsabilidades |
|---|---|---|
| Daniel Barros | `player.py`, `hud.py` | Movimentação e estados dos jogadores, além das informações e dos elementos apresentados na interface HUD |
| Ryan Medeiros | `arena.py`, `graphics.py` | Construção da arena, matriz de colisão, posições livres, carregamento e cache de recursos gráficos e testes relacionados |
| Pedro Arthur | `weapon.py`, `projectile.py` (previstos) | Desenvolvimento do sistema de combate, armas, projéteis, direção dos ataques e verificações de colisão |
| Davi Ferro | `collectible.py`, `settings.py` | Geração e coleta de itens, contadores, configurações e parâmetros do jogo |
| Tiago Leal | `menu.py`, `audio.py` | Menus, navegação entre telas, opções, créditos e gerenciamento de músicas e efeitos sonoros |
| Lucas Rangel | `game.py`, `main.py` | Integração dos sistemas, estados da aplicação, ciclo da partida, temporizador e regras de encerramento |

> A tabela apresenta a divisão de responsabilidades, não uma confirmação automática de que todos os itens foram concluídos. A situação real de cada atividade deve ser acompanhada em [`docs/divisao_tarefas.md`](docs/divisao_tarefas.md).

---

## 📚 Conceitos da disciplina utilizados

| Conceito | Onde foi usado |
|---|---|
| Classes e objetos | Classes `App`, `Game`, `Player`, `Arena`, `Collectible`, `ItemManager`, `Intervalo`, `HUD`, `Audio` e classes das telas |
| Herança | `Menu` herda de `Tela`; `TelaResultado` herda de `Menu`; `Creditos` herda de `Tela` |
| Polimorfismo | As diferentes telas implementam seus próprios comportamentos de `draw()`, respeitando a interface definida pela classe base `Tela` |
| Encapsulamento | As classes agrupam dados e comportamentos relacionados, como posição, controles e contadores em `Player`, geração de itens em `ItemManager` e parâmetros em `settings.py` |
| Laços de repetição | Laço principal da aplicação em `App.run()`, atualização dos jogadores, geração e desenho dos coletáveis e navegação pelas opções dos menus |
| Condicionais | Verificação de eventos, colisões, coleta de itens, seleção de menus, atualização do volume e condições de encerramento da partida |
| Listas | Lista de jogadores, itens presentes na arena, opções dos menus, paredes e posições livres |
| Dicionários | Contadores de coletáveis, associação entre nomes de efeitos sonoros e arquivos, músicas por estado da aplicação e mapeamento dos controles |
| Tuplas | Coordenadas, dimensões, cores, controles e parâmetros de configuração |
| Funções | `decide_winner()`, `formatar_tempo()`, `validar_matriz()` e funções auxiliares de carregamento, desenho e geração de recursos |
| Módulos / imports | Separação das funcionalidades em arquivos como `game.py`, `player.py`, `arena.py`, `collectible.py`, `menu.py` e `audio.py` |
| Testes automatizados | Utilização de `unittest` para verificar regras de encerramento, funcionamento da arena, posições livres e carregamento de recursos gráficos |

---

## 🧗 Desafios, erros e lições aprendidas

**Qual foi o maior erro cometido durante o projeto? Como vocês lidaram com ele?**

_Resposta._

**Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?**

_Resposta._

**Quais as lições aprendidas durante o projeto?**

_Resposta._

---

## 📦 Entregas

Até a data da apresentação, preencher na planilha da disciplina:

- [ ] Link deste repositório no GitHub
- [ ] Link do relatório (este README)
- [ ] Link dos slides da apresentação (ver [`docs/apresentacao.md`](docs/apresentacao.md))
- [ ] Aba "Checkpoints" atualizada antes de cada checkpoint (ver [`docs/checkpoints.md`](docs/checkpoints.md))