# AssaCin's Creed

Projeto da disciplina de **Introdução à Programação — CIn/UFPE (2026.2)**.

> Este README é o **relatório do projeto** (o enunciado permite entregar o relatório aqui em vez de PDF).
> Trechos em _itálico_ ainda precisam ser preenchidos. Trechos marcados com **(planejado)** descrevem o que ainda será implementado e devem ser atualizados no fim.

---

## 🎯 Sobre o projeto

**AssaCin's Creed** é um duelo local em 2D, visto de cima, para dois jogadores no mesmo teclado. Em uma arena com obstáculos, assassinos encapuzados lutam em uma **melhor de 3 rodadas**. Antes da partida, cada jogador escolhe uma classe (Guerreiro, Arqueiro ou Tanque), que define vida, velocidade e em qual arma recebe bônus.

As armas (espada, escudo e arco) e os itens (corações, bônus de velocidade e poção) **surgem espalhados pela arena**, e cada jogador **move seu personagem para coletá-los**. Sem arma, luta-se com os punhos. Há um único botão de ação por jogador: um toque faz um ataque normal e segurar o botão carrega um ataque pesado.

**Objetivo do jogador:** vencer 2 rodadas, zerando a vida do oponente, usando bem as armas e os itens coletados.

Os documentos de projeto estão em [`docs/`](docs/): `GDD_v0.2.pdf` (regras e design do jogo) e `Roadmap_v1.0.pdf` (plano de execução).

### Estado atual
Hoje o jogo abre uma janela com um fundo de teste e dois jogadores (quadrados vermelhos), um movido com W A S D e outro com as setas. Todo o restante (combate, armas, coletáveis, contador, rodadas e interface) está **(planejado)** e é implementado seguindo o roadmap. Os arquivos que só têm o cabeçalho ainda não foram implementados.

### Requisitos mínimos (obrigatórios)
- [ ] Sistema interativo em ambiente **2D** — _duelo em arena 2D vista de cima, feito com Pygame._
- [ ] O usuário **controla um objeto** para coletar outros objetos na tela — _cada jogador controla um personagem que coleta armas e itens._
- [ ] No mínimo **três tipos distintos de coletáveis** — _coração vermelho, coração verde, bônus de velocidade e poção (4 tipos); as armas também são coletáveis._
- [ ] Registro da **quantidade coletada de cada tipo**, exibida ao usuário — _contador por jogador e por tipo, mostrado na interface **(planejado)**._
- [ ] Código estruturado com **Orientação a Objetos**.
- [ ] Desenvolvido exclusivamente em **Python**.

> ⚠️ Implementem primeiro os requisitos mínimos. Só depois os extras.

---

## 👥 Equipe

| Nome | GitHub | E-mail / login CIn |
|---|---|---|
| Tiago Leal | Sttoch | tlbs |
| Pedro Arthur | pacszin | pacs |
| Davi Ferro | dcf-dev | dcf |
| Ryan Medeiros | ryanmedeirosp | rmp4 |
| Daniel Barros | dsbl2 | dsbl2 |
| Lucas Rangel | lucasnobre903 | lrn2 |

---

## ▶️ Como executar

1. Ter o **Python 3** instalado.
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
5. Rodar o jogo:
   ```bash
   python main.py
   ```

### Controles
| Tecla | Ação |
|---|---|
| W A S D | Mover o jogador 1 |
| Setas | Mover o jogador 2 |
| _Tecla de ação (jogador 1)_ | _A definir._ Toque: ataque normal ou pegar arma. Segurar: ataque pesado. Com escudo: aparar **(planejado)** |
| _Tecla de ação (jogador 2)_ | _A definir_ (mesma função) **(planejado)** |
| _Teclas de escolha de classe_ | _A definir_ (3 por jogador, uma por classe) **(planejado)** |
| Fechar a janela | Sair do jogo (ESC: _a definir_) |
| F1 | Mostrar caixas de colisão e estados (depuração) **(planejado)** |

---

## 📸 Capturas de tela

_Adicionar aqui os prints do jogo funcionando (ficam em [`docs/screenshots/`](docs/screenshots/)). Eles também vão para a galeria de projetos._

<!-- Exemplo:
![Gameplay](docs/screenshots/02_gameplay.png)
-->

---

## 🏗️ Arquitetura do projeto

Todo o código é escrito seguindo a PEP 8. Os nomes do jogo ficam em português; os nomes que vêm do Python e do Pygame continuam em inglês.

### Estrutura do projeto

A estrutura de pastas foi reorganizada em 28/11/2026, a partir do código inicial e do GDD. Os arquivos já com código são `main.py`, `configuracao.py`, `classes/jogo.py`, `classes/jogador.py` e `utils/assets.py`. Os demais só têm o cabeçalho com a descrição e o responsável **(planejado)**.

```txt
Projeto-IP-CinUFPE/
├── assets/                  # arquivos externos (sem código)
│   ├── images/              # sprites, fundo, ícones
│   ├── sounds/              # efeitos sonoros
│   ├── music/               # músicas de fundo
│   └── fonts/               # fontes da interface e dos menus
├── classes/                 # classes do jogo (Orientação a Objetos)
│   ├── jogo.py              # laço principal, rodadas e regras da partida
│   ├── interface.py         # barras de vida, contadores e mensagens
│   ├── jogador.py           # personagem controlado (movimento, estado, vida)
│   ├── guerreiro.py         # classe Guerreiro
│   ├── arqueiro.py          # classe Arqueiro
│   ├── tanque.py            # classe Tanque
│   ├── temporizador.py      # cronômetro baseado em dt
│   ├── ataque.py            # dados de um ataque (dano, atordoamento, ...)
│   ├── vida.py              # vida do jogador (encapsulada)
│   ├── escudo.py            # escudo (bloqueio e aparada)
│   ├── arma.py              # classe base das armas
│   ├── punhos.py            # sem arma
│   ├── espada.py            # espada
│   ├── arco.py              # arco
│   ├── flecha.py            # flechas (normal, saraivada, potente, refletida)
│   ├── mapa.py              # obstáculos, pontos de surgimento
│   ├── item_no_chao.py      # armas e itens coletáveis no mapa
│   ├── bonus.py             # bônus temporários (velocidade e poção)
│   └── contador_coletaveis.py  # quantidade coletada de cada tipo
├── utils/                   # funções auxiliares
│   ├── assets.py            # carregamento de imagens, sons e fontes
│   ├── colisao.py           # colisões (círculos, arcos, linhas)
│   ├── combate.py           # aplicar_golpe: matriz de defesa em um só lugar
│   └── geometria.py         # arco e distância de ponto a segmento
├── testes/                  # testes simples (asserts)
│   ├── test_combate.py
│   └── test_mapa.py
├── docs/                    # documentação (GDD, roadmap, tarefas, fluxo Git, decisões, prints)
├── configuracao.py          # todos os números do jogo
├── main.py                  # ponto de entrada
├── requirements.txt         # dependências
└── README.md                # este relatório
```

Cada arquivo novo começa com um comentário explicando o que deve ser implementado nele e quem é o responsável.

### Diagrama de classes **(planejado)**

```mermaid
classDiagram
    class Jogo
    class Jogador
    class Arma
    class Mapa
    class ItemNoChao
    class Flecha
    class ContadorColetaveis
    Jogo "1" o-- "2" Jogador
    Jogo "1" o-- "1" Mapa
    Jogo "1" o-- "*" ItemNoChao
    Jogo "1" o-- "*" Flecha
    Jogador "1" o-- "0..1" Arma
    Jogador "1" o-- "1" ContadorColetaveis
    Arma <|-- Punhos
    Arma <|-- Espada
    Arma <|-- Escudo
    Arma <|-- Arco
    Jogador <|-- Guerreiro
    Jogador <|-- Arqueiro
    Jogador <|-- Tanque
```

_Ajustar o diagrama quando a hierarquia final for decidida (por exemplo, se as classes viram subclasses de `Jogador` ou apenas dados de configuração)._

---

## 🧰 Ferramentas, bibliotecas e frameworks

| Ferramenta | Para que foi usada | Por que escolhemos |
|---|---|---|
| Python 3 | Linguagem do projeto | Obrigatória na disciplina |
| Pygame | Janela, desenho 2D, teclado, colisões e (opcionalmente) sons | Biblioteca de jogos 2D em Python, adequada ao nível da disciplina e com muita documentação; recomendada pelos monitores |
| Git / GitHub | Versionamento e entrega | Uso obrigatório; permite trabalhar em seis pessoas com um branch por funcionalidade (ver [`docs/fluxo_git.md`](docs/fluxo_git.md)) |
| GitHub | Gerenciar tarefas | Recomendação dos monitores; fica no mesmo lugar do código |
| _Discord / WhatsApp_ | _Comunicação do grupo_ | _..._ |

---

## 🧑‍🤝‍🧑 Divisão de trabalho

Quem fez o quê. Detalhes em [`docs/divisao_tarefas.md`](docs/divisao_tarefas.md). _Atualizar no fim com o que cada pessoa realmente entregou._

| Integrante | Contribuições |
|---|---|
| Tiago Leal | Núcleo do jogador, entrada por botões, classes Guerreiro, Arqueiro e Tanque, e integração dos pull requests **(planejado)** |
| Pedro Arthur | Combate (`aplicar_golpe` e matriz de defesa), vida, escudo, temporizador e testes **(planejado)** |
| Davi Ferro | Fluxo do jogo (rodadas, melhor de 3), interface e menus **(planejado)** |
| Ryan Medeiros | Arena, colisões, itens no chão, bônus e contador de coletáveis; primeira versão do mapa |
| Daniel Barros | Armas corpo a corpo, geometria e depois a arte **(planejado)** |
| Lucas Rangel | Arco e flechas, configuração e documentação **(planejado)** |

---

## 📚 Conceitos da disciplina utilizados

_Os locais abaixo são planejados. Atualizar com os arquivos e classes reais no fim do projeto._

| Conceito | Onde foi usado |
|---|---|
| Classes e objetos | `Jogo` e `Jogador` (já existem); `Arma`, `Flecha`, `Mapa` **(planejado)** |
| Herança | `Jogador(pygame.sprite.Sprite)` (já existe); `Espada(Arma)`, `Arco(Arma)`, `Guerreiro(Jogador)` **(planejado)** |
| Polimorfismo | `ao_soltar()` e `atualizar(dt)` em cada arma; só o `Escudo` sobrescreve `ao_apertar()` **(planejado)** |
| Encapsulamento | `Vida` e `ContadorColetaveis` (valores alterados só por métodos) **(planejado)** |
| Laços de repetição | Laço principal do jogo em `Jogo.executar()` (já existe) |
| Condicionais | Entrada de teclas em `Jogador.update()` (já existe); regras de colisão, bloqueio, aparada e fim de rodada **(planejado)** |
| Listas | Itens no chão, flechas, obstáculos **(planejado)** |
| Dicionários | Contadores por tipo de coletável, teclas de cada jogador **(planejado)** |
| Funções | `carregar_imagem(...)` em `utils/assets.py` (já existe); `aplicar_golpe(...)` em `utils/combate.py` **(planejado)** |
| Módulos / imports | Separação em `classes/` e `utils/` (já existe) |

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
