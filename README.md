# AssaCIn's Creed

Projeto da disciplina de **Introdução à Programação — CIn/UFPE (2026.2)**.

Este README é o **relatório do projeto**, reunindo informações sobre seu desenvolvimento, funcionamento, arquitetura e conceitos de programação utilizados.

---

## 🎯 Sobre o projeto

**AssaCIn's Creed** é um jogo competitivo local em 2D, com visão superior (*top-down*), desenvolvido em Python utilizando a biblioteca Pygame. Dois jogadores disputam uma partida simultaneamente, compartilhando o mesmo teclado e utilizando controles independentes.

A partida acontece em uma arena composta por corredores, paredes e áreas livres. Durante o confronto, os jogadores exploram o cenário, coletam moedas e armas e tentam superar o adversário.

O sistema de coletáveis contempla três tipos de objetos: moedas, espadas e arcos. Cada jogador possui contadores individuais para acompanhar a quantidade de cada item coletado, exibidos na interface durante a partida.

O combate permite utilizar duas armas: a espada, que realiza ataques próximos ao jogador, e o arco, que dispara projéteis na direção para a qual o personagem está apontando. Os ataques podem atingir o adversário e reduzir sua vida. As flechas também são interrompidas quando encontram paredes da arena.

**Objetivo do jogador:** coletar moedas e utilizar as armas disponíveis para derrotar o adversário. Se o tempo terminar, vence quem tiver mais vida. Em caso de empate na vida, vence quem tiver mais moedas. Se ambos também tiverem a mesma quantidade de moedas, inicia-se a Morte Súbita. Se um jogador for eliminado antes do fim do tempo, o adversário vence. Caso os dois sejam eliminados simultaneamente fora da Morte Súbita, as moedas determinam o vencedor ou o empate. Durante a Morte Súbita, a eliminação simultânea resulta em empate.

### Estado atual

O projeto possui uma aplicação funcional com menu principal, opções de volume, créditos, partida, pausa e tela de resultado. A navegação entre essas telas permite iniciar uma partida, interrompê-la, reiniciá-la ou retornar ao menu principal.

Durante a partida, dois jogadores se movimentam simultaneamente pela arena, utilizando WASD e as setas do teclado. Os ataques são acionados pela tecla F para o jogador 1 e Enter para o jogador 2. A movimentação considera o tempo decorrido entre os quadros (*delta time*), normaliza o deslocamento diagonal e verifica colisões com as paredes do cenário.

A arena utiliza uma matriz de células para representar paredes e áreas livres, acompanhada de uma imagem correspondente ao mapa. Essa separação permite utilizar a matriz para verificar colisões e a imagem para representar visualmente o cenário. O sistema também identifica posições válidas para o surgimento dos itens, mantendo uma distância mínima dos jogadores e dos demais coletáveis.

O sistema de coletáveis contempla moedas, espadas e arcos. Alguns itens aparecem inicialmente no cenário, enquanto outros são gerados periodicamente. A coleta acontece por meio do contato entre o jogador e o objeto, atualizando o contador individual correspondente. Um jogador que já possui uma arma não pode coletar outra até deixar de estar equipado.

O sistema de combate é integrado à lógica da partida. Cada jogador possui uma quantidade de vida e pode utilizar a arma coletada por um número limitado de ataques. Existe também um intervalo de recarga entre os ataques. A espada realiza golpes em um cone à frente do personagem, considerando o alcance e a existência de paredes entre os jogadores. O arco dispara flechas que percorrem o cenário e podem atingir o adversário, desde que não sejam bloqueadas por obstáculos.

A interface HUD apresenta os nomes dos jogadores, seus controles, a quantidade coletada de cada tipo de item, a vida atual, a arma equipada e o número de utilizações restantes, além do cronômetro da partida.

A partida possui duração de 60 segundos. Quando o cronômetro chega a zero, a função `decide_winner()` compara primeiro a vida dos jogadores. Se houver diferença, vence quem tiver mais vida. Se a vida for igual, vence quem tiver mais moedas. Caso ambos também tenham a mesma quantidade de moedas, inicia-se a Morte Súbita. Durante essa etapa, os jogadores retornam às posições iniciais com 1 ponto de vida, mantendo os demais elementos da partida. Se um jogador for eliminado, o adversário vence. Em caso de eliminação simultânea, o resultado é empate. Fora da Morte Súbita, quando os dois jogadores são eliminados simultaneamente, a quantidade de moedas desempata o resultado; se também for igual, a partida termina empatada. O resultado é apresentado em uma tela própria, que permite iniciar uma nova partida ou retornar ao menu principal.

O projeto também possui um sistema de áudio integrado à aplicação. Ele permite controlar o volume, reproduzir músicas de fundo de acordo com a tela atual e executar efeitos sonoros associados à coleta de itens, aos ataques, aos golpes recebidos e ao encerramento da partida.

Os parâmetros do jogo, incluindo dimensões da janela, velocidade dos jogadores, duração da partida, configurações de geração dos coletáveis, vida, dano, alcance dos ataques, velocidade dos projéteis, cores e volume, estão centralizados em `settings.py`.

### Requisitos mínimos (obrigatórios)

O projeto contempla os requisitos mínimos definidos para a atividade:

- [x] Sistema interativo em ambiente **2D** — jogo competitivo local em uma arena com visão superior, desenvolvido utilizando Pygame.
- [x] O usuário **controla um objeto** para coletar outros objetos na tela — cada jogador controla um personagem que se movimenta pela arena e coleta itens.
- [x] No mínimo **três tipos distintos de coletáveis** — moedas, espadas e arcos.
- [x] Registro da **quantidade coletada de cada tipo**, exibida ao usuário — cada jogador possui contadores individuais, apresentados na interface HUD.
- [x] Código estruturado com **Orientação a Objetos**.
- [x] Desenvolvido exclusivamente em **Python**.

Os requisitos acima correspondem às funcionalidades presentes na versão integrada do projeto. Recursos adicionais devem ser descritos de acordo com sua implementação efetiva.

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

### Requisitos

- Python 3.10 ou superior instalado.
- Git instalado para clonar o repositório.

### Execução rápida no Windows (um único comando)

Para um computador com Windows que não tenha Python nem Git (por exemplo, só com o VS Code), abra um terminal PowerShell (no VS Code: **Terminal → New Terminal**) e cole o comando abaixo:

```powershell
winget install -e --id Python.Python.3.12 --scope user --silent --accept-package-agreements --accept-source-agreements; winget install -e --id Git.Git --silent --accept-package-agreements --accept-source-agreements; $env:Path = [Environment]::GetEnvironmentVariable('Path','Machine') + ';' + [Environment]::GetEnvironmentVariable('Path','User'); $py = "$env:LOCALAPPDATA\Programs\Python\Python312\python.exe"; if (-not (Test-Path $py)) { $py = 'python' }; if (Test-Path Projeto-IP-CinUFPE) { git -C Projeto-IP-CinUFPE pull } else { git clone https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE.git }; cd Projeto-IP-CinUFPE; if (-not (Test-Path .venv)) { & $py -m venv .venv }; .\.venv\Scripts\python -m pip install -r requirements.txt; if ($LASTEXITCODE) { .\.venv\Scripts\python -m pip install pygame-ce }; .\.venv\Scripts\python main.py
```

O comando instala o Python 3.12 e o Git pelo `winget`, clona o repositório (ou atualiza com `git pull`, se a pasta já existir), cria o ambiente virtual `.venv`, instala as dependências do `requirements.txt` e abre o jogo. Se o `pygame` não puder ser instalado (por exemplo, em versões muito novas do Python), o comando instala o `pygame-ce`, que é compatível com o código. O mesmo comando pode ser usado depois para atualizar e rodar o jogo novamente.

> Se o `winget` não estiver disponível, instale o Python 3.12 pelo site [python.org](https://www.python.org/downloads/), marcando a opção **"Add python.exe to PATH"**, e siga a instalação manual abaixo.

### Instalação manual

1. Clone o repositório e entre na pasta do projeto:

   ```bash
   git clone https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE.git
   cd Projeto-IP-CinUFPE
   ```

2. Verifique a versão do Python:

   ```bash
   python --version
   ```

3. (Opcional) Crie um ambiente virtual para isolar as dependências do projeto:

   ```bash
   python -m venv .venv
   ```

   Para ativá-lo no Windows (PowerShell):

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   No Linux ou macOS:

   ```bash
   source .venv/bin/activate
   ```

4. Instale as dependências:

   ```bash
   python -m pip install -r requirements.txt
   ```

5. Execute o jogo:

   ```bash
   python main.py
   ```

### Testes automatizados

Para executar os testes automatizados do projeto, utilize:

```bash
python -m unittest discover -s testes -v
```

Os testes utilizam o módulo `unittest`, disponível na biblioteca padrão do Python.

### Controles

| Tecla | Ação |
|---|---|
| W / A / S / D | Movimentar o jogador 1 |
| Setas direcionais | Movimentar o jogador 2 |
| F | Atacar com o jogador 1 |
| ENTER | Atacar com o jogador 2 |
| ESC | Abrir o menu de pausa durante a partida |
| ↑ / ↓ ou W / S | Navegar pelas opções dos menus |
| ENTER ou ESPAÇO | Confirmar a opção selecionada |
| Mouse | Selecionar e clicar nas opções dos menus |
| ← / → ou A / D | Ajustar o volume na tela de opções |
| Fechar a janela | Sair do jogo |

Os controles de movimentação e navegação dos menus dependem da tela em que o jogador se encontra.

---

## 📸 Capturas de tela

### Menu principal
![Menu principal](docs/screenshots/menu.png)

### Partida em andamento
![Partida em andamento](docs/screenshots/partida.png)

### Sistema de combate
![Sistema de combate](docs/screenshots/combate.png)

### Tela de resultado
![Tela de resultado](docs/screenshots/resultado.png)

---

## 🏗️ Arquitetura do projeto

O projeto utiliza uma estrutura modular, na qual cada arquivo concentra responsabilidades específicas da aplicação. Os módulos são organizados de modo a separar a lógica da partida, a movimentação dos jogadores, o gerenciamento da arena, a geração de coletáveis, a interface e os recursos externos.

Os identificadores de classes, funções e variáveis seguem os nomes utilizados no código, predominantemente em inglês. Os textos apresentados ao jogador estão em português.

### Estrutura do projeto

A estrutura atual separa os arquivos de código dos recursos externos, testes, documentação e ferramentas auxiliares.

```text
Projeto-IP-CinUFPE/
├── assets/                         # Recursos externos utilizados pelo jogo
│   ├── audio/                      # Músicas e efeitos sonoros
│   │   ├── README.md
│   │   ├── battle_music.wav
│   │   ├── bow.wav
│   │   ├── coin.wav
│   │   ├── hit.wav
│   │   ├── menu_music.wav
│   │   ├── pickup.wav
│   │   ├── sword.wav
│   │   └── victory.wav
│   ├── fonts/                      # Organização dos arquivos de fontes
│   │   └── README.md
│   ├── images/                     # Imagens gerais
│   │   └── README.md
│   ├── items/                      # Sprites de moedas e armas
│   │   ├── arco.png
│   │   ├── espada.png
│   │   ├── flecha.png
│   │   └── moeda.png
│   ├── maps/                       # Arquivos da arena
│   │   ├── README.md
│   │   ├── arena.png
│   │   └── arena.txt
│   ├── players/                    # Sprites dos jogadores
│   │   ├── blue_warrior.png
│   │   └── red_warrior.png
│   ├── ui/                         # Elementos visuais da interface
│   │   ├── heart_blue_0.png
│   │   ├── heart_blue_1.png
│   │   ├── heart_blue_2.png
│   │   ├── heart_red_0.png
│   │   ├── heart_red_1.png
│   │   └── heart_red_2.png
│   ├── CREDITOS_PLAYER_HUD.md     # Créditos e origem dos sprites
│   └── README.md
│
├── docs/                         # Documentação e acompanhamento do projeto
│   ├── screenshots/                # Organização das capturas de tela
│   │   └── README.md
│   ├── README.md
│   ├── apresentacao.md
│   ├── checkpoints.md
│   ├── decisoes.md
│   ├── divisao_tarefas.md
│   └── fluxo_git.md
│
├── testes/                         # Testes automatizados
│   ├── README.md
│   ├── test_arena.py
│   └── test_game.py
│
├── tools/                          # Ferramentas auxiliares de desenvolvimento
│   └── generate_assets.py
│
├── arena.py                        # Representação da arena e tratamento de colisões
├── audio.py                        # Carregamento e reprodução de músicas e efeitos
├── collectible.py                  # Criação, geração e coleta de itens
├── game.py                         # Integração das regras e sistemas da partida
├── graphics.py                     # Recursos e operações gráficas auxiliares
├── hud.py                          # Interface durante a partida
├── main.py                         # Ponto de entrada e gerenciamento dos estados do jogo
├── menu.py                         # Menus, opções, créditos e tela de resultado
├── player.py                       # Estado, movimentação e ações dos jogadores
├── projectile.py                   # Comportamento e colisões dos projéteis
├── settings.py                      # Configurações centralizadas do jogo
├── weapon.py                        # Sistema de combate e gerenciamento dos ataques
├── requirements.txt                # Dependências necessárias para executar o projeto
├── .gitignore                      # Arquivos e pastas ignorados pelo Git
└── README.md                       # Apresentação e documentação principal
```

#### Organização dos módulos

- **`main.py`**: inicializa o Pygame e coordena os estados da aplicação, como menu, partida, pausa e resultado.
- **`game.py`**: integra os elementos da partida, atualiza os sistemas e aplica as condições de encerramento.
- **`arena.py`**: representa o mapa, identifica obstáculos e auxilia no tratamento de colisões.
- **`player.py`**: mantém os atributos dos jogadores e implementa movimentação, coleta e estado de combate.
- **`collectible.py`**: gerencia a geração e a coleta de moedas e armas.
- **`weapon.py`**: implementa a lógica dos ataques e o gerenciamento do combate.
- **`projectile.py`**: representa os projéteis, atualizando seu movimento e verificando colisões.
- **`hud.py`**: apresenta informações da partida, como vida, moedas, armas e tempo restante.
- **`menu.py`**: implementa as telas de menu, opções, créditos e resultado.
- **`audio.py`**: centraliza a reprodução de músicas e efeitos sonoros.
- **`graphics.py`**: reúne operações gráficas auxiliares utilizadas pelo jogo.
- **`settings.py`**: concentra configurações de tela, arena, jogadores, combate, áudio, interface e menus.
- **`tools/generate_assets.py`**: reúne a ferramenta auxiliar de geração de recursos.
- **`testes/`**: contém os testes automatizados dos sistemas de arena e partida.
- **`docs/`**: reúne os documentos de apresentação, decisões, checkpoints, fluxo de Git e divisão de tarefas.
- **`assets/`**: organiza os recursos externos em áudio, fontes, imagens gerais, itens, mapas, jogadores e elementos da interface.

Os recursos gráficos do jogo estão organizados em pastas específicas: `assets/players/` contém os sprites dos jogadores, `assets/items/` reúne os sprites dos itens e `assets/ui/` armazena elementos visuais da interface. A pasta `assets/images/` fica destinada a imagens gerais adicionais. A imagem da arena é gerada a partir da matriz textual presente em `assets/maps/arena.txt`.

### Responsabilidade dos módulos

- **`main.py` — Aplicação:** contém a classe `App`, responsável por inicializar o Pygame, criar a janela, configurar as fontes, instanciar os sistemas necessários, gerenciar os eventos e controlar o ciclo principal da aplicação. Também coordena a navegação entre os estados de menu, opções, créditos, partida, pausa e resultado.

- **`game.py` — Integração da partida:** contém a classe `Game`, responsável por integrar os jogadores, a arena, os coletáveis, o sistema de combate e a HUD. Atualiza os elementos da partida, controla o temporizador, processa os ataques e aplica as condições de encerramento. Também contém a função `decide_winner()`, utilizada para determinar o resultado quando o tempo se esgota.

- **`arena.py` — Arena e colisões:** contém a classe `Arena`, responsável por carregar a representação visual do mapa e interpretar sua matriz textual. Gerencia as paredes, identifica posições livres, verifica colisões e disponibiliza verificações de linha livre entre dois pontos, utilizadas pelo sistema de combate.

- **`player.py` — Jogadores:** contém a classe `Player`, responsável pelos dados individuais dos jogadores, incluindo posição, direção, controles, vida, arma equipada e contadores de coletáveis. Implementa a movimentação, a normalização diagonal, a verificação de colisões com a arena, a coleta de itens, o uso de armas e o recebimento de dano.

- **`collectible.py` — Coletáveis:** reúne as classes `Collectible`, `Intervalo` e `ItemManager`, responsáveis pela representação dos objetos, controle dos intervalos de geração, aparecimento periódico de moedas e armas e identificação do jogador que realiza a coleta.

- **`weapon.py` — Sistema de combate:** contém a classe `Combat`, responsável por processar os ataques dos jogadores. Implementa a verificação de alcance, direção e obstáculos nos golpes de espada, instancia projéteis para ataques com arco e atualiza os efeitos visuais dos golpes e os projéteis ativos. A aplicação do dano aos jogadores é responsabilidade de `game.py`.

- **`projectile.py` — Projéteis:** contém a classe `Projectile`, que representa as flechas disparadas pelos jogadores. Controla sua direção, posição e tempo de vida, além de atualizar seu deslocamento e verificar colisões com paredes e com o jogador adversário.

- **`hud.py` — Interface da partida:** contém a classe `HUD`, responsável por desenhar as informações dos jogadores, os contadores individuais de coletáveis, a vida, a arma equipada, seus usos disponíveis, o cronômetro e as instruções apresentadas durante a partida.

- **`menu.py` — Telas e menus:** reúne as classes `Tela`, `Menu`, `Opcao`, `TelaResultado` e `Creditos`, responsáveis pela apresentação das telas, navegação por teclado e mouse, seleção de opções, pausa e exibição do resultado.

- **`audio.py` — Sistema de áudio:** contém a classe `Audio`, responsável por carregar e reproduzir músicas e efeitos sonoros. Também controla o volume geral e os níveis de volume da música e dos efeitos.

- **`graphics.py` — Recursos gráficos:** reúne funções auxiliares para carregar imagens, armazenar recursos em cache, renderizar textos e obter referências a sprites de jogadores, itens e elementos da interface.

- **`settings.py` — Configurações:** centraliza os parâmetros da aplicação em classes de configuração, incluindo dimensões da janela, arena, jogadores, coletáveis, combate, cores, áudio, fontes, menus, interface e telas de resultado.

- **`tools/generate_assets.py` — Geração de recursos:** script auxiliar que gera a imagem PNG da arena a partir da matriz textual `assets/maps/arena.txt`, mantendo o alinhamento entre a representação visual e as colisões.

### Convenções entre módulos

- Os objetos que possuem atualização ao longo da partida utilizam métodos como `update(...)`, enquanto os elementos visuais possuem métodos como `draw(superficie)`. Os parâmetros variam conforme as necessidades de cada módulo.
- A classe `App` coordena os estados da aplicação, enquanto a classe `Game` concentra a lógica e a integração dos sistemas utilizados durante uma partida.
- A movimentação dos jogadores utiliza o tempo entre quadros, representado por `delta_tempo`, para calcular os deslocamentos em pixels por segundo.
- O valor de `delta_tempo` utilizado nas atualizações é limitado a `0.05` segundo, evitando deslocamentos excessivos em quadros muito lentos.
- O tempo real decorrido, denominado `elapsed`, é utilizado separadamente no temporizador da partida, evitando que a limitação de `delta_tempo` altere a duração do cronômetro.
- A movimentação diagonal é normalizada para impedir que o jogador se desloque mais rapidamente ao pressionar duas direções simultaneamente.
- Os testes de colisão horizontal e vertical são realizados separadamente, permitindo que o jogador deslize pelas paredes quando somente um dos eixos apresenta colisão.
- As configurações compartilhadas entre módulos ficam centralizadas em `settings.py`, reduzindo a repetição de valores e facilitando alterações nos parâmetros do jogo.
- O módulo `weapon.py`, por meio da classe `Combat`, processa os ataques, verifica as condições de acerto e gerencia os projéteis e efeitos visuais do combate.
- O módulo `projectile.py` representa individualmente as flechas disparadas pelos jogadores, controlando seu deslocamento, tempo de vida e colisões com paredes e adversários.
- A aplicação do dano aos jogadores é realizada por `game.py`, que integra os resultados do sistema de combate e atualiza as condições de encerramento da partida.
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
    class Combat
    class Projectile
    class HUD
    class Audio
    class Tela
    class Menu
    class Opcao
    class TelaResultado
    class Creditos

    App --> Game
    App --> Arena
    App --> Menu
    App --> TelaResultado
    App --> Creditos
    App --> Audio

    Game --> Arena
    Game --> Player : 2 jogadores
    Game --> ItemManager
    Game --> Combat
    Game --> HUD
    Game --> Audio

    ItemManager --> Collectible
    ItemManager --> Intervalo

    Combat --> Projectile
    Combat --> Player
    Combat --> Arena

    Player --> Arena

    Menu --|> Tela
    TelaResultado --|> Menu
    Creditos --|> Tela
    Menu --> Opcao
```

O diagrama representa as principais relações entre as classes presentes na implementação atual. A classe `App` coordena a aplicação e a navegação entre as telas, enquanto `Game` integra os sistemas utilizados durante a partida.

O sistema de combate é representado pelas classes `Combat` e `Projectile`. A primeira processa os ataques e gerencia os projéteis ativos, enquanto a segunda representa individualmente as flechas disparadas pelos jogadores.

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
| Pedro Arthur | `weapon.py`, `projectile.py` | Desenvolvimento do sistema de combate, implementação das armas, gerenciamento dos ataques, projéteis e verificações de colisão |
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

O maior erro foi mudar a proposta do projeto várias vezes ao longo do desenvolvimento, sem consolidar previamente as decisões sobre o funcionamento do jogo. Isso fez com que precisássemos reajustar diversos arquivos e adaptar partes do código que já haviam sido desenvolvidas, gerando retrabalho. Lidamos com isso reorganizando a estrutura do projeto, redefinindo as responsabilidades dos módulos e alinhando a implementação à proposta final.

**Qual foi o maior desafio enfrentado durante o projeto? Como vocês lidaram com ele?**

O maior desafio foi integrar as diferentes partes do jogo, desenvolvidas por integrantes distintos da equipe. Como cada pessoa ficou responsável por módulos específicos, foi necessário garantir que todos seguissem uma estrutura compatível e que os sistemas funcionassem corretamente em conjunto. Lidamos com esse desafio realizando ajustes durante a integração, corrigindo incompatibilidades e testando o funcionamento geral do jogo.

**Quais as lições aprendidas durante o projeto?**

Durante o projeto, aprendemos a importância de planejar a estrutura do código antes de iniciar a implementação, dividir responsabilidades de forma organizada e manter uma comunicação constante entre os integrantes. Também desenvolvemos habilidades práticas em Python, Pygame, programação orientada a objetos, Git e GitHub. Além disso, percebemos que a integração e os testes frequentes são fundamentais para identificar problemas e garantir que os diferentes módulos funcionem corretamente em conjunto.

---

## 📦 Entregas

Até a data da apresentação, preencher na planilha da disciplina:

- [ ] Link deste repositório no GitHub
- [ ] Link do relatório (este README)
- [ ] Link dos slides da apresentação (ver [`docs/apresentacao.md`](docs/apresentacao.md))
- [ ] Aba "Checkpoints" atualizada antes de cada checkpoint (ver [`docs/checkpoints.md`](docs/checkpoints.md))